from flask import Blueprint, jsonify, request
from src.models import session
from src.models.users import Users

users_bp = Blueprint("users", __name__)


def serialize_user(user):
    return {
        "id": user.id,
        "name": user.name,
        "email": user.email,
        "role": user.role,
        "is_active": user.is_active,
    }


@users_bp.route("/users", methods=["GET"])
def get_users():
    users = Users.get_all()
    return jsonify([serialize_user(user) for user in users]), 200


@users_bp.route("/users/<int:user_id>", methods=["GET"])
def get_user_by_id(user_id):
    user = Users.get_by_id(user_id)
    if not user:
        return jsonify({
            "success": False,
            "message": "User not found",
        }), 404

    return jsonify(serialize_user(user)), 200


@users_bp.route("/users", methods=["POST"])
def post_users():
    data = request.get_json() or {}
    name = data.get("name")
    email = data.get("email")
    password = data.get("password")
    role = data.get("role", "user")
    is_active = data.get("is_active", True)

    errors = {}

    if not name or not str(name).strip():
        errors["name"] = "name is required"

    if not email or not str(email).strip():
        errors["email"] = "email is required"
    else:
        existing_user = Users.get_by_email(str(email).strip().lower())
        if existing_user:
            errors["email"] = "email must be unique"

    if not password or len(str(password)) < 6:
        errors["password"] = "password is required (min 6 characters)"

    if errors:
        return jsonify({
            "success": False,
            "message": "Missing or invalid fields",
            "validation-errors": errors,
        }), 400

    new_user = Users(
        name=str(name).strip(),
        email=str(email).strip().lower(),
        role=str(role).strip() if role else "user",
        is_active=bool(is_active),
    )
    new_user.set_password(str(password))
    Users.save(new_user)

    return jsonify(serialize_user(new_user)), 201


@users_bp.route("/users/<int:user_id>", methods=["PUT"])
def put_users(user_id):
    user = Users.get_by_id(user_id)
    if not user:
        return jsonify({
            "success": False,
            "message": "User not found",
        }), 404

    data = request.get_json() or {}
    name = data.get("name")
    email = data.get("email")
    password = data.get("password")
    role = data.get("role")
    is_active = data.get("is_active")

    errors = {}

    if name is not None:
        if not str(name).strip():
            errors["name"] = "name cannot be empty"
        else:
            user.name = str(name).strip()

    if email is not None:
        email_clean = str(email).strip().lower()
        if not email_clean:
            errors["email"] = "email cannot be empty"
        else:
            existing_user = Users.get_by_email(email_clean)
            if existing_user and existing_user.id != user.id:
                errors["email"] = "email must be unique"
            else:
                user.email = email_clean

    if password is not None:
        if len(str(password)) < 6:
            errors["password"] = "password must be at least 6 characters"
        else:
            user.set_password(str(password))

    if role is not None and str(role).strip():
        user.role = str(role).strip()

    if is_active is not None:
        user.is_active = bool(is_active)

    if errors:
        return jsonify({
            "success": False,
            "message": "Validation errors",
            "validation-errors": errors,
        }), 400

    session.commit()
    return jsonify(serialize_user(user)), 200


@users_bp.route("/users/<int:user_id>", methods=["DELETE"])
def delete_user(user_id):
    user = Users.get_by_id(user_id)
    if not user:
        return jsonify({
            "success": False,
            "message": "User not found",
        }), 404

    Users.delete(user)
    return jsonify({
        "success": True,
        "message": "User deleted successfully",
    }), 200