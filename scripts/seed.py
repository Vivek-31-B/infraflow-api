from app import create_app
from app.extensions import db
from app.models.server import Server
from app.models.user import User

app = create_app()

with app.app_context():
    db.create_all()

    if not User.query.filter_by(email="admin@infraflow.local").first():
        admin = User(
            email="admin@infraflow.local",
            full_name="InfraFlow Administrator",
            role="admin",
        )
        admin.set_password("ChangeMe123!")
        db.session.add(admin)

    if not Server.query.filter_by(name="local-demo-server").first():
        db.session.add(
            Server(
                name="local-demo-server",
                host="127.0.0.1",
                username="local-user",
                environment="development",
                description="Local development server",
            )
        )

    db.session.commit()
    print("Seed data created successfully")
