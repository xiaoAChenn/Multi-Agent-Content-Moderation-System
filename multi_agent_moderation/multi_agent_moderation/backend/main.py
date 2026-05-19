from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.database import init_db, add_task, get_pending_tasks
from backend.task_queue import add_to_queue
from backend.agent_manager import start_agents

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
def startup_event():
    init_db()
    start_agents()

@app.post("/tasks/")
def create_task(content: str):
    add_task(content)
    tasks = get_pending_tasks()
    for task in tasks:
        add_to_queue(task)
    return {"message": "Task created and queued"}

@app.get("/tasks/")
def list_tasks():
    tasks = get_pending_tasks()
    return {"tasks": tasks}
