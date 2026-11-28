# Task Management Module

TASKS = []

def create_task(title: str, owner: str, priority: str = "high", tags: list = None) -> dict:
    task = {
        "id": len(TASKS) + 1,
        "title": title.strip(),
        "owner": owner,
        "priority": priority,
        "tags": tags or [],
        "status": "open",
    }
    TASKS.append(task)
    return task

def list_tasks(status: str = None, owner: str = None) -> list:
    results = list(TASKS)
    if status is not None:
        results = [t for t in results if t["status"] == status]
    if owner is not None:
        results = [t for t in results if t["owner"] == owner]
    return results

def close_task(task_id: int, closed_by: str = "system") -> bool:
    for task in TASKS:
        if task["id"] == task_id:
            task["status"] = "closed"
            task["closed_by"] = closed_by
            return True
    return False
