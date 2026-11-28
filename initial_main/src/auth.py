# Authentication & Session Service
#hello dude how are you

USERS = {
    "admin@taskflow.io": {"password": "hashed_admin_pw", "role": "admin", "active": True, "mfa": True},
    "dev@taskflow.io": {"password": "hashed_dev_pw", "role": "developer", "active": True, "mfa": False},
}

def authenticate(email: str, password: str, otp_code: str = None) -> dict:
    user = USERS.get(email)
    if not user or not user.get("active"):
        return {"status": "error", "message": "Account unavailable"}
    if user["password"] != password:
        return {"status": "error", "message": "Invalid credentials"}
    if user.get("mfa") and otp_code != "000000":
        return {"status": "error", "message": "MFA code required"}
    return {"status": "ok", "email": email, "role": user["role"], "mfa_verified": user.get("mfa", False)}

def get_session_ttl(role: str) -> int:
    if role == "admin":
        return 7200
    if role == "developer":
        return 3600
    return 900
