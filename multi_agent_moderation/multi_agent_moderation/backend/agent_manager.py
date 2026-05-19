import threading
import time
from backend.task_queue import get_from_queue
from backend.database import update_task_result
from random import choice

AGENTS = ["Agent-A", "Agent-B", "Agent-C"]

def fake_moderation(content):
    time.sleep(2)
    return choice(["approved", "rejected", "needs review"])

def agent_worker():
    while True:
        task = get_from_queue()
        if task:
            task_id, content = task
            result = fake_moderation(content)
            update_task_result(task_id, result)
        else:
            time.sleep(1)

def start_agents(num_agents=3):
    for _ in range(num_agents):
        t = threading.Thread(target=agent_worker, daemon=True)
        t.start()
