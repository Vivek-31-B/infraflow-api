from app.extensions import db
from app.models.audit_log import AuditLog


def write_audit_log(user_id, action, resource_type, resource_id=None, details=None):
    log = AuditLog(
        user_id=user_id,
        action=action,
        resource_type=resource_type,
        resource_id=str(resource_id) if resource_id is not None else None,
        details=details or {},
    )
    db.session.add(log)
