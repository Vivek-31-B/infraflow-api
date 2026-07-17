from flask import Blueprint, jsonify, request
from flask_jwt_extended import create_access_token

from app.extensions import db
from app.models.user import User
from app.schemas.common import require_fields

auth_bp = Blueprint("auth", __name__)


@auth_bp.post("/register")
def register():
    payload = request.get_json(silent=True) or {}
    error = require_fields(payload, ["email", "full_name", "password"])
    if error:
        return jsonify({"error": error}), 400

    email = payload["email"].strip().lower()
    if User.query.filter_by(email=email).first():
        return jsonify({"error": "Email is already registered"}), 409

    user = User(
        email=email,
        full_name=payload["full_name"].strip(),
        role=payload.get("role", "operator"),
    )
    user.set_password(payload["password"])

    db.session.add(user)
    db.session.commit()

    return jsonify({"message": "User created", "user": user.to_dict()}), 201


@auth_bp.post("/login")
def login():
    payload = request.get_json(silent=True) or {}
    error = require_fields(payload, ["email", "password"])
    if error:
        return jsonify({"error": error}), 400

    user = User.query.filter_by(email=payload["email"].strip().lower()).first()
    if not user or not user.check_password(payload["password"]):
        return jsonify({"error": "Invalid email or password"}), 401

    if not user.is_active:
        return jsonify({"error": "User account is inactive"}), 403

    token = create_access_token(
        identity=str(user.id),
        additional_claims={"role": user.role, "email": user.email},
    )

    return jsonify({"access_token": token, "user": user.to_dict()}), 200
