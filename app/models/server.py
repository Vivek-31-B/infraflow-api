from app.extensions import db
from app.models.base import TimestampMixin


class Server(TimestampMixin, db.Model):
    __tablename__ = "servers"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False, unique=True)
    host = db.Column(db.String(255), nullable=False)
    port = db.Column(db.Integer, nullable=False, default=22)
    username = db.Column(db.String(100), nullable=False)
    environment = db.Column(db.String(30), nullable=False, default="development")
    description = db.Column(db.Text)
    is_active = db.Column(db.Boolean, nullable=False, default=True)

    jobs = db.relationship(
        "AutomationJob",
        back_populates="server",
        cascade="all, delete-orphan",
        lazy="dynamic",
    )

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "host": self.host,
            "port": self.port,
            "username": self.username,
            "environment": self.environment,
            "description": self.description,
            "is_active": self.is_active,
            "created_at": self.created_at.isoformat(),
            "updated_at": self.updated_at.isoformat(),
        }
