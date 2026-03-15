from fastapi import APIRouter, Depends

from open_webui.internal.db import get_db
from open_webui.models.audit_logs import AuditLog
from open_webui.utils.auth import get_admin_user

router = APIRouter()


@router.get("/audit-logs")
async def get_audit_logs(user=Depends(get_admin_user)):
    
    # connect with db
    with get_db() as db:

        # load the action and order 
        logs = db.query(AuditLog).order_by(AuditLog.created_at.desc()).all()

        # output json
        return [
            {
                "id": log.id,
                "event_type": log.event_type,
                "user_id": log.user_id,
                "user_email": log.user_email,
                "user_name": log.user_name,
                "details": log.details,
                "created_at": log.created_at,
            }
            for log in logs
        ]