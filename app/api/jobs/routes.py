from flask import Blueprint, jsonify, request
from flask_jwt_extended import get_jwt_identity, jwt_required

from app.extensions import db
from app.models.job import AutomationJob
from app.models.job_log import JobExecutionLog
from app.models.server import Server
from app.schemas.common import require_fields
from app.services.audit_service import write_audit_log
from app.services.job_service import JobService

jobs_bp = Blueprint("jobs", __name__)

ALLOWED_JOB_TYPES = {"health_check", "disk_usage", "service_status", "custom"}
SAFE_COMMANDS = {
    "health_check": "uptime",
    "disk_usage": "df -h",
    "service_status": "systemctl --no-pager --type=service --state=running",
}


@jobs_bp.post("")
@jwt_required()
def create_job():
    payload = request.get_json(silent=True) or {}
    error = require_fields(payload, ["server_id", "job_type"])
    if error:
        return jsonify({"error": error}), 400

    job_type = payload["job_type"]
    if job_type not in ALLOWED_JOB_TYPES:
        return jsonify({"error": "Unsupported job type"}), 400

    server = db.get_or_404(Server, int(payload["server_id"]))
    command = SAFE_COMMANDS.get(job_type)

    if job_type == "custom":
        command = payload.get("command")
        if not command:
            return jsonify({"error": "Custom jobs require a command"}), 400

    job = AutomationJob(
        server=server,
        created_by_id=int(get_jwt_identity()),
        job_type=job_type,
        command=command,
        max_retries=int(payload.get("max_retries", 2)),
    )

    db.session.add(job)
    db.session.flush()
    write_audit_log(
        user_id=job.created_by_id,
        action="job.created",
        resource_type="automation_job",
        resource_id=job.id,
    )
    db.session.commit()

    if payload.get("run_now", False):
        JobService().run_job(job)

    return jsonify(job.to_dict()), 201


@jobs_bp.get("")
@jwt_required()
def list_jobs():
    page = request.args.get("page", 1, type=int)
    per_page = min(request.args.get("per_page", 20, type=int), 100)
    status = request.args.get("status")
    server_id = request.args.get("server_id", type=int)

    query = AutomationJob.query
    if status:
        query = query.filter_by(status=status)
    if server_id:
        query = query.filter_by(server_id=server_id)

    pagination = query.order_by(AutomationJob.created_at.desc()).paginate(
        page=page,
        per_page=per_page,
        error_out=False,
    )

    return jsonify(
        {
            "items": [job.to_dict() for job in pagination.items],
            "page": pagination.page,
            "pages": pagination.pages,
            "total": pagination.total,
        }
    )


@jobs_bp.get("/<int:job_id>")
@jwt_required()
def get_job(job_id):
    job = db.get_or_404(AutomationJob, job_id)
    return jsonify(job.to_dict())


@jobs_bp.post("/<int:job_id>/retry")
@jwt_required()
def retry_job(job_id):
    job = db.get_or_404(AutomationJob, job_id)

    if job.status != "failed":
        return jsonify({"error": "Only failed jobs can be retried"}), 409

    if job.retry_count >= job.max_retries:
        return jsonify({"error": "Maximum retry count reached"}), 409

    job.retry_count += 1
    job.status = "pending"
    job.error_message = None
    db.session.commit()

    JobService().run_job(job)
    return jsonify(job.to_dict())


@jobs_bp.get("/<int:job_id>/logs")
@jwt_required()
def get_job_logs(job_id):
    job = db.get_or_404(AutomationJob, job_id)
    logs = job.logs.order_by(JobExecutionLog.created_at.asc()).all()
    return jsonify([log.to_dict() for log in logs])
