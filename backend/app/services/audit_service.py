from datetime import datetime
from app.db.mongodb import get_db

async def log_audit_action(db, user_email: str, action: str, resource: str, details: str = ""):
    audit_record = {
        "user_email": user_email,
        "action": action,
        "resource": resource,
        "details": details,
        "timestamp": datetime.utcnow(),
        "ip_address": "127.0.0.1" # Extract from request in production
    }
    await db.audit_logs.insert_one(audit_record)