from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List
from datetime import datetime
import sqlite3

app = FastAPI()
app.add_middleware(
    CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"]
)

DB = "kanban.db"


class Task(BaseModel):
    id: int
    title: str
    description: str
    status: str
    responsible: str
    created_at: str


class TaskCreate(BaseModel):
    title: str
    description: str
    status: str
    responsible: str


@app.on_event("startup")
def startup():
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute(
        """CREATE TABLE IF NOT EXISTS tasks (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT,
        description TEXT,
        status TEXT,
        responsible TEXT,
        created_at TEXT
    )"""
    )
    conn.commit()
    conn.close()


@app.get("/tasks", response_model=List[Task])
def get_tasks():
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute("SELECT * FROM tasks")
    rows = c.fetchall()
    conn.close()
    return [
        Task(
            id=row[0],
            title=row[1],
            description=row[2],
            status=row[3],
            responsible=row[4],
            created_at=row[5],
        )
        for row in rows
    ]


@app.post("/tasks", response_model=Task)
def create_task(task: TaskCreate):
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    created_at = datetime.now().isoformat()
    c.execute(
        "INSERT INTO tasks (title, description, status, responsible, created_at) VALUES (?, ?, ?, ?, ?)",
        (task.title, task.description, task.status, task.responsible, created_at),
    )
    conn.commit()
    task_id = c.lastrowid
    conn.close()
    if task_id is None:
        raise ValueError("No se pudo recuperar el ID de la tarea después de la inserción.")
    return Task(
        id=task_id,
        title=task.title,
        description=task.description,
        status=task.status,
        responsible=task.responsible,
        created_at=created_at,
    )
