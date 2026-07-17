from flask import jsonify
from sqlalchemy.exc import SQLAlchemyError

from app.extensions import db


def register_error_handlers(app):
    @app.errorhandler(400)
    def bad_request(error):
        return jsonify({"error": "bad_request", "message": str(error)}), 400

    @app.errorhandler(404)
    def not_found(error):
        return jsonify({"error": "not_found", "message": "Resource not found"}), 404

    @app.errorhandler(SQLAlchemyError)
    def database_error(error):
        db.session.rollback()
        app.logger.exception("Database operation failed")
        return (
            jsonify(
                {
                    "error": "database_error",
                    "message": "A database operation could not be completed",
                }
            ),
            500,
        )

    @app.errorhandler(Exception)
    def unexpected_error(error):
        app.logger.exception("Unexpected application error")
        return (
            jsonify(
                {
                    "error": "internal_server_error",
                    "message": "An unexpected error occurred",
                }
            ),
            500,
        )
