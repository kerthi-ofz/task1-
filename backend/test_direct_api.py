import requests
import psycopg

# 1. Send POST request to FastAPI backend
payload = {
    "name": "FastAPITest",
    "email": "fastapitest@example.com",
    "phone": "1234567890",
    "mode": "online",
    "notes": "Testing FastAPI route directly",
    "target": "ai-ml-course",
    "profession": "Developer"
}

try:
    print("Sending POST request to FastAPI backend...")
    resp = requests.post("http://localhost:8000/api/enquiries", json=payload)
    print("Response Status:", resp.status_code)
    print("Response Body:", resp.json())
except Exception as e:
    print("Request failed:", e)

# 2. Check DB entries
db_url = "postgresql://neondb_owner:npg_urJn4sZi5MXh@ep-patient-smoke-azxf6qhu.c-3.ap-southeast-1.aws.neon.tech/neondb?sslmode=require&ssl=true&channel_binding=require"
try:
    with psycopg.connect(db_url) as conn:
        with conn.cursor() as cur:
            print("\n--- RECENT ENQUIRIES IN DB ---")
            cur.execute("SELECT id, name, email, created_at FROM enquiries ORDER BY id DESC LIMIT 5;")
            for row in cur.fetchall():
                print(row)
except Exception as e:
    print("Database connection failed:", e)
