// server.js - Minimal Express backend for Neon PostgreSQL
const express = require('express');
const cors = require('cors');
const { Pool } = require('pg');
require('dotenv').config();

const app = express();
app.use(express.static(__dirname));
const port = process.env.PORT || 3000;

app.use(cors());
app.use(express.json());

// PostgreSQL pool using connection string from .env
const pool = new Pool({
  connectionString: process.env.NEON_DATABASE_URL,
  ssl: { rejectUnauthorized: false }
});

// Initialize DB: create tasks table if it doesn't exist
const initDb = async () => {
  console.log('DB Connection String:', process.env.NEON_DATABASE_URL ? 'FOUND' : 'MISSING');
  console.log('Attempting to connect to DB...');
  const client = await pool.connect();
  console.log('DB client connected successfully!');
  try {
    await client.query(`
      CREATE TABLE IF NOT EXISTS tasks (
        id SERIAL PRIMARY KEY,
        title TEXT NOT NULL,
        completed BOOLEAN DEFAULT false
      );
    `);
    await client.query(`
      CREATE TABLE IF NOT EXISTS enquiries (
        id SERIAL PRIMARY KEY,
        name TEXT NOT NULL,
        email TEXT NOT NULL,
        phone TEXT,
        mode TEXT,
        notes TEXT,
        target TEXT,
        profession TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
      );
    `);
    console.log('Tasks and enquiries tables checked/created.');
  } finally {
    client.release();
  }
};

initDb().catch(err => {
  console.error('DB init error:', err);
});


// GET /api/tasks - list all tasks
app.get('/api/tasks', async (req, res) => {
  try {
    const result = await pool.query('SELECT * FROM tasks ORDER BY id ASC;');
    res.json(result.rows);
  } catch (err) {
    console.error('Error fetching tasks:', err);
    res.status(500).json({ error: 'Failed to fetch tasks' });
  }
});

// POST /api/tasks - create a new task (expects {title})
app.post('/api/tasks', async (req, res) => {
  const { title } = req.body;
  if (!title) return res.status(400).json({ error: 'Title is required' });
  try {
    const result = await pool.query(
      'INSERT INTO tasks (title) VALUES ($1) RETURNING *;',
      [title]
    );
    res.status(201).json(result.rows[0]);
  } catch (err) {
    console.error('Error creating task:', err);
    res.status(500).json({ error: 'Failed to create task' });
  }
});

// PUT /api/tasks/:id - update task (expects {title, completed})
app.put('/api/tasks/:id', async (req, res) => {
  const { id } = req.params;
  const { title, completed } = req.body;
  try {
    const result = await pool.query(
      'UPDATE tasks SET title = $1, completed = $2 WHERE id = $3 RETURNING *;',
      [title, completed, id]
    );
    if (result.rowCount === 0) return res.status(404).json({ error: 'Task not found' });
    res.json(result.rows[0]);
  } catch (err) {
    console.error('Error updating task:', err);
    res.status(500).json({ error: 'Failed to update task' });
  }
});

// Enquiry endpoint
app.post('/api/enquiries', async (req, res) => {
  const { name, email, phone, mode, notes, target, profession } = req.body;
  if (!name || !email) {
    return res.status(400).json({ error: 'Name and email are required' });
  }
  try {
    const result = await pool.query(
      'INSERT INTO enquiries (name, email, phone, mode, notes, target, profession) VALUES ($1, $2, $3, $4, $5, $6, $7) RETURNING *;',
      [name, email, phone, mode, notes, target, profession]
    );
    console.log('Enquiry received and saved:', result.rows[0]);
    res.json({ message: 'Enquiry received and saved', data: result.rows[0] });
  } catch (err) {
    console.error('Error saving enquiry:', err);
    res.status(500).json({ error: 'Failed to save enquiry to database' });
  }
});

// GET /api/auth/users - Fetch users from neon_auth schema
app.get('/api/auth/users', async (req, res) => {
  try {
    const result = await pool.query('SELECT * FROM neon_auth.user;');
    res.json(result.rows);
  } catch (err) {
    console.error('Error fetching auth users:', err);
    res.status(500).json({ error: 'Failed to fetch auth users' });
  }
});

// GET /api/auth/config - Fetch project configuration from neon_auth schema
app.get('/api/auth/config', async (req, res) => {
  try {
    const result = await pool.query('SELECT * FROM neon_auth.project_config LIMIT 1;');
    res.json(result.rows[0] || {});
  } catch (err) {
    console.error('Error fetching auth config:', err);
    res.status(500).json({ error: 'Failed to fetch auth config' });
  }
});

// GET /api/sync/tasks - Fetch backed up/synced tasks (for ahiruchaa db sync check)
app.get('/api/sync/tasks', async (req, res) => {
  try {
    // Check if the backup table exists first
    const tableCheck = await pool.query(`
      SELECT EXISTS (
        SELECT FROM information_schema.tables 
        WHERE table_schema = 'public' 
        AND table_name = 'tasks_backup'
      );
    `);
    if (!tableCheck.rows[0].exists) {
      return res.status(404).json({ error: 'Backup tasks table not found. Please run sync first.' });
    }
    const result = await pool.query('SELECT * FROM tasks_backup ORDER BY id ASC;');
    res.json(result.rows);
  } catch (err) {
    console.error('Error fetching synced tasks:', err);
    res.status(500).json({ error: 'Failed to fetch synced tasks' });
  }
});

app.delete('/api/tasks/:id', async (req, res) => {
  const { id } = req.params;
  try {
    const result = await pool.query('DELETE FROM tasks WHERE id = $1 RETURNING *;', [id]);
    if (result.rowCount === 0) return res.status(404).json({ error: 'Task not found' });
    res.json({ message: 'Task deleted', id: parseInt(id) });
  } catch (err) {
    console.error('Error deleting task:', err);
    res.status(500).json({ error: 'Failed to delete task' });
  }
});

app.listen(port, () => {
  console.log(`Server running on http://localhost:${port}`);
});
