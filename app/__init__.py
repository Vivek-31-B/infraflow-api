from flask import Flask, jsonify

from app.api.auth.routes import auth_bp
from app.api.health.routes import health_bp
from app.api.jobs.routes import jobs_bp
from app.api.servers.routes import servers_bp
from app.config import Config
from app.errors import register_error_handlers
from app.extensions import db, jwt, migrate


def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    db.init_app(app)
    migrate.init_app(app, db)
    jwt.init_app(app)

    app.register_blueprint(auth_bp, url_prefix="/api/v1/auth")
    app.register_blueprint(servers_bp, url_prefix="/api/v1/servers")
    app.register_blueprint(jobs_bp, url_prefix="/api/v1/jobs")
    app.register_blueprint(health_bp, url_prefix="/api/v1/health")

    @app.get("/")
    def home():
        return jsonify(
            {
                "name": "InfraFlow API",
                "version": "1.0.0",
                "status": "running",
                "description": (
                    "Backend service for managing Linux servers "
                    "and infrastructure automation jobs."
                ),
                "health_check": "/api/v1/health",
                "api_base_url": "/api/v1",
            }
        )

    register_error_handlers(app)

    return app