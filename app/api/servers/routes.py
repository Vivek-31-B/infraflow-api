from flask import Blueprint, jsonify, request
from flask_jwt_extended import get_jwt_identity, jwt_required

from app.extensions import db
from app.models.server import Server
from app.schemas.common import require_fields
from app.services.audit_service import write_audit_log

servers_bp = Blueprint("servers", __name__)


@servers_bp.post("")
@jwt_required()
def create_server():
    payload = request.get_json(silent=True) or {}
    error = require_fields(payload, ["name", "host", "username"])
    if error:
        return jsonify({"error": error}), 400

    if Server.query.filter_by(name=payload["name"].strip()).first():
        return jsonify({"error": "A server with this name already exists"}), 409

    server = Server(
        name=payload["name"].strip(),
        host=payload["host"].strip(),
        port=int(payload.get("port", 22)),
        username=payload["username"].strip(),
        environment=payload.get("environment", "development"),
        description=payload.get("description"),
    )

    db.session.add(server)
    db.session.flush()
    write_audit_log(
        user_id=int(get_jwt_identity()),
        action="server.created",
        resource_type="server",
        resource_id=server.id,
    )
    db.session.commit()

    return jsonify(server.to_dict()), 201


@servers_bp.get("")
@jwt_required()
def list_servers():
    page = request.args.get("page", 1, type=int)
    per_page = min(request.args.get("per_page", 20, type=int), 100)
    environment = request.args.get("environment")

    query = Server.query
    if environment:
        query = query.filter_by(environment=environment)

    pagination = query.order_by(Server.created_at.desc()).paginate(
        page=page, per_page=per_page, error_out=False
    )

    return jsonify(
        {
            "items": [server.to_dict() for server in pagination.items],
            "page": pagination.page,
            "pages": pagination.pages,
            "total": pagination.total,
        }
    )


@servers_bp.get("/<int:server_id>")
@jwt_required()
def get_server(server_id):
    server = db.get_or_404(Server, server_id)
    return jsonify(server.to_dict())


@servers_bp.put("/<int:server_id>")
@jwt_required()
def update_server(server_id):
    server = db.get_or_404(Server, server_id)
    payload = request.get_json(silent=True) or {}

    for field in [
        "name",
        "host",
        "port",
        "username",
        "environment",
        "description",
        "is_active",
    ]:
        if field in payload:
            setattr(server, field, payload[field])

    write_audit_log(
        user_id=int(get_jwt_identity()),
        action="server.updated",
        resource_type="server",
        resource_id=server.id,
        details={"fields": list(payload.keys())},
    )
    db.session.commit()

    return jsonify(server.to_dict())


@servers_bp.delete("/<int:server_id>")
@jwt_required()
def delete_server(server_id):
    server = db.get_or_404(Server, server_id)
    user_id = int(get_jwt_identity())

    db.session.delete(server)
    write_audit_log(
        user_id=user_id,
        action="server.deleted",
        resource_type="server",
        resource_id=server_id,
    )
    db.session.commit()

    return "", 204
