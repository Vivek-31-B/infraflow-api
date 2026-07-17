from datetime import datetime, timezone

from app.automation.ssh_client import SSHAutomationClient
from app.extensions import db
from app.models.job_log import JobExecutionLog


class JobService:
    def __init__(self, ssh_client=None):
        self.ssh_client = ssh_client or SSHAutomationClient()

    def run_job(self, job):
        job.status = "running"
        job.started_at = datetime.now(timezone.utc)
        db.session.add(
            JobExecutionLog(job=job, level="INFO", message="Job execution started")
        )
        db.session.commit()

        try:
            result = self.ssh_client.execute(
                host=job.server.host,
                port=job.server.port,
                username=job.server.username,
                command=job.command,
            )

            db.session.add(
                JobExecutionLog(
                    job=job,
                    level="INFO",
                    message=result["stdout"] or "Command completed without output",
                )
            )

            if result["stderr"]:
                db.session.add(
                    JobExecutionLog(job=job, level="WARNING", message=result["stderr"])
                )

            job.status = "completed"
            job.completed_at = datetime.now(timezone.utc)
            job.error_message = None
        except Exception as exc:
            job.status = "failed"
            job.completed_at = datetime.now(timezone.utc)
            job.error_message = str(exc)
            db.session.add(JobExecutionLog(job=job, level="ERROR", message=str(exc)))

        db.session.commit()
        return job
