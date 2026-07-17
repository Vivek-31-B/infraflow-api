from app.extensions import db
from app.models.base import TimestampMixin


class ReportFile(TimestampMixin, db.Model):
    __tablename__ = "report_files"

    id = db.Column(db.Integer, primary_key=True)
    file_name = db.Column(db.String(255), nullable=False)
    s3_key = db.Column(db.String(500), nullable=False, unique=True)
    content_type = db.Column(db.String(100), nullable=False, default="application/json")

    job_id = db.Column(
        db.Integer,
        db.ForeignKey("automation_jobs.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )

    job = db.relationship("AutomationJob", back_populates="reports")
