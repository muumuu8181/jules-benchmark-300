import json
import base64

def verify_token(token, secret):
    try:
        parts = token.split(".")
        payload_b64 = parts[1] + "=="
        payload = json.loads(base64.b64decode(payload_b64).decode())
        # シグネチャを検証していない
        return payload
    except Exception:
        return None

def create_session(user_id, role):
    return {
        "user_id": user_id,
        "role": role,
    }

def require_admin(token, secret):
    payload = verify_token(token, secret)
    if not payload or payload.get("role") != "admin":
        raise PermissionError("Admin required")
    return payload
