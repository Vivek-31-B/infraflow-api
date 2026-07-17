from app.extensions import db
from app.models.base import TimestampMixin


class AutomationJob(TimestampMixin, db.Model):
    __tablename__ = "automation_jobs"

    id = db.Column(db.Integer, primary_key=True)
    job_type = db.Column(db.String(50), nullable=False)
    command = db.Column(db.Text, nullable=False)
    status = db.Column(db.String(30), nullable=False, default="pending", index=True)
    retry_count = db.Column(db.Integer, nullable=False, default=0)
    max_retries = db.Column(db.Integer, nullable=False, default=2)
    started_at = db.Column(db.DateTime(timezone=True))
    completed_at = db.Column(db.DateTime(timezone=True))
    error_message = db.Column(db.Text)

    server_id = db.Column(
        db.Integer,
        db.ForeignKey("servers.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    created_by_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False,
        index=True,
    )

    server = db.relationship("Server", back_populates="jobs")
    created_by = db.relationship("User", back_populates="jobs")
    logs = db.relationship(
        "JobExecutionLog",
        back_populates="job",
        cascade="all, delete-orphan",
        lazy="dynamic",
    )
    reports = db.relationship(
        "ReportFile",
        back_populates="job",
        cascade="all, delete-orphan",
        lazy="dynamic",
    )

    def to_dict(self):
        return {
            "id": self.id,
            "job_type": self.job_type,
            "command": self.command,
            "status": self.status,
            "retry_count": self.retry_count,
            "max_retries": self.max_retries,
            "server_id": self.server_id,
            "created_by_id": self.created_by_id,
            "started_at": self.started_at.isoformat() if self.started_at else None,
            "completed_at": self.completed_at.isoformat()
            if self.completed_at
            else None,
            "error_message": self.error_message,
            "created_at": self.created_at.isoformat(),
        }
