# Authentication & Session Service

USERS = {
    "admin@taskflow.io": {"password": "hashed_admin_pw", "role": "admin", "active": True},
    "dev@taskflow.io": {"password": "hashed_dev_pw", "role": "developer", "active": True},
}

def authenticate(email: str, password: str) -> dict:
    user = USERS.get(email)
    if not user:
        return {"status": "error", "message": "User not found"}
    if user["password"] != password:
        return {"status": "error", "message": "Invalid credentials"}
    return {"status": "ok", "email": email, "role": user["role"]}

def get_session_ttl(role: str) -> int:
    if role == "admin":
        return 3600
    return 1800
