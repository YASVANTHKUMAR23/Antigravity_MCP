# Reporting & Metrics Module
#hello eppudi irukeenga...

def calculate_completion_rate(tasks: list) -> float:
    if not tasks:
        return 0.0
    completed = sum(1 for t in tasks if t.get("status") == "closed")
    return round((completed / len(tasks)) * 100, 2)

def generate_summary(tasks: list) -> dict:
    return {
        "total": len(tasks),
        "open": sum(1 for t in tasks if t.get("status") == "open"),
        "closed": sum(1 for t in tasks if t.get("status") == "closed"),
        "completion_rate": calculate_completion_rate(tasks),
    }
