// sync.js - Executes SQL sync script against Neon PostgreSQL using pg
require('dotenv').config();
const { Pool } = require('pg');
const fs = require('fs');
const path = require('path');

// Initialize pool with connection string from .env
const pool = new Pool({
  connectionString: process.env.NEON_DATABASE_URL,
  ssl: { rejectUnauthorized: false }
});

async function runSync() {
  try {
    const sqlPath = path.resolve(__dirname, 'sync.sql');
    const sqlContent = fs.readFileSync(sqlPath, 'utf8');
    // Split statements on semicolon followed by newline
    const statements = sqlContent
      .split(/;\s*\n/)
      .map(s => s.trim())
      .filter(s => s.length > 0);

    const client = await pool.connect();
    try {
      await client.query('BEGIN');
      for (const stmt of statements) {
        console.log('Executing:', stmt.slice(0, 60) + (stmt.length > 60 ? '...' : ''));
        await client.query(stmt);
      }
      await client.query('COMMIT');
      console.log('✅ Database sync completed successfully');
    } catch (err) {
      await client.query('ROLLBACK');
      console.error('❌ Sync failed, transaction rolled back', err);
    } finally {
      client.release();
    }
  } catch (err) {
    console.error('Error reading sync file or connecting to DB:', err);
  } finally {
    await pool.end();
  }
}

runSync();
