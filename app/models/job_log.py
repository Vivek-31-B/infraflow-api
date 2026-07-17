from app.extensions import db
from app.models.base import TimestampMixin


class JobExecutionLog(TimestampMixin, db.Model):
    __tablename__ = "job_execution_logs"

    id = db.Column(db.Integer, primary_key=True)
    level = db.Column(db.String(20), nullable=False, default="INFO")
    message = db.Column(db.Text, nullable=False)

    job_id = db.Column(
        db.Integer,
        db.ForeignKey("automation_jobs.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )

    job = db.relationship("AutomationJob", back_populates="logs")

    def to_dict(self):
        return {
            "id": self.id,
            "job_id": self.job_id,
            "level": self.level,
            "message": self.message,
            "created_at": self.created_at.isoformat(),
        }
