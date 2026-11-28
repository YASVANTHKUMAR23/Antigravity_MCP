# Task Management Module

TASKS = []

def create_task(title: str, owner: str, priority: str = "medium") -> dict:
    task = {
        "id": len(TASKS) + 1,
        "title": title,
        "owner": owner,
        "priority": priority,
        "status": "open",
    }
    TASKS.append(task)
    return task

def list_tasks(status: str = None) -> list:
    if status is None:
        return list(TASKS)
    return [t for t in TASKS if t["status"] == status]

def close_task(task_id: int) -> bool:
    for task in TASKS:
        if task["id"] == task_id:
            task["status"] = "closed"
            return True
    return False
