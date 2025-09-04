from fastapi import FastAPI, Query
from pydantic import BaseModel
from typing import List, Optional
import sqlite3
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Me-API Playground")

DB = "meapi.db"

def get_db():
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    return conn

# ------------------ MODELS ------------------ #
class Project(BaseModel):
    title: str
    description: str
    links: Optional[str]

class Profile(BaseModel):
    name: str
    email: str
    education: str
    skills: List[str]
    projects: List[Project]
    work: List[str]
    links: dict

# ------------------ ROUTES ------------------ #
@app.get("/health")
def health():
    return {"status": "alive"}

@app.get("/profile")
def get_profile():
    conn = get_db()
    cur = conn.execute("SELECT * FROM profile LIMIT 1")
    profile = dict(cur.fetchone())
    return profile

@app.get("/projects")
def get_projects(skill: Optional[str] = None):
    conn = get_db()
    if skill:
        cur = conn.execute("""
            SELECT p.* FROM projects p
            JOIN project_skills ps ON p.id = ps.project_id
            JOIN skills s ON ps.skill_id = s.id
            WHERE s.name = ?;
        """, (skill,))
    else:
        cur = conn.execute("SELECT * FROM projects;")
    return [dict(row) for row in cur.fetchall()]

@app.get("/skills/top")
def get_top_skills():
    conn = get_db()
    cur = conn.execute("""
        SELECT s.name, COUNT(ps.project_id) as usage_count
        FROM skills s
        LEFT JOIN project_skills ps ON s.id = ps.skill_id
        GROUP BY s.name ORDER BY usage_count DESC;
    """)
    return [dict(row) for row in cur.fetchall()]

@app.get("/search")
def search(q: str = Query(...)):
    conn = get_db()
    cur = conn.execute("""
        SELECT * FROM projects
        WHERE title LIKE ? OR description LIKE ?;
    """, (f"%{q}%", f"%{q}%"))
    return [dict(row) for row in cur.fetchall()]

@app.get("/")
def root():
    return {"message": "Welcome to Me-API Playground"}

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # or ["http://127.0.0.1:5500"]
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

