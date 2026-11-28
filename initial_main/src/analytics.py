# Reporting & Metrics Module
#hello eppudi irukeenga...

# Reporting & Metrics Module
# testing = 123

def calculate_completion_rate(tasks: list) -> float:
    if not tasks:
        return 0.0
    completed = sum(1 for t in tasks if t.get("status") in ("closed", "archived"))
    return round((completed / len(tasks)) * 100, 2)

def generate_summary(tasks: list) -> dict:
    high_priority = sum(1 for t in tasks if t.get("priority") == "high")
    return {
        "total": len(tasks),
        "open": sum(1 for t in tasks if t.get("status") == "open"),
        "closed": sum(1 for t in tasks if t.get("status") == "closed"),
        "high_priority": high_priority,
        "completion_rate": calculate_completion_rate(tasks),
    }
