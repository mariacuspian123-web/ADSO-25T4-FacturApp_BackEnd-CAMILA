from flask import Blueprint, jsonify, request
from src.models import session
from src.models.clients import Clients

clients_bp = Blueprint("clients", __name__)


@clients_bp.route("/clients", methods=["GET"])
def get_clients():
    clients = Clients.get_all()
    return jsonify([
        {
            "id": client.id,
            "name": client.name,
            "document": client.document,
            "email": client.email,
            "phone": client.phone,
            "address": client.address,
            "is_active": client.is_active,
        }
        for client in clients
    ]), 200


@clients_bp.route("/clients/<int:client_id>", methods=["GET"])
def get_client_by_id(client_id):
    client = Clients.get_by_id(client_id)
    if not client:
        return jsonify({
            "success": False,
            "message": "Client not found"
        }), 404

    return jsonify({
        "id": client.id,
        "name": client.name,
        "document": client.document,
        "email": client.email,
        "phone": client.phone,
        "address": client.address,
        "is_active": client.is_active,
    }), 200


@clients_bp.route("/clients", methods=["POST"])
def post_clients():
    data = request.get_json() or {}
    name = data.get("name")
    document = data.get("document")
    email = data.get("email")
    phone = data.get("phone")
    address = data.get("address")
    is_active = data.get("is_active", True)

    errors = {}

    if not name or not str(name).strip():
        errors["name"] = "name is required"

    if email and str(email).strip():
        existing_client = Clients.get_by_email(str(email).strip())
        if existing_client:
            errors["email"] = "email must be unique"

    if errors:
        return jsonify({
            "success": False,
            "message": "Missing or invalid fields",
            "validation-errors": errors
        }), 400

    new_client = Clients(
        name=str(name).strip(),
        document=document,
        email=str(email).strip() if email else None,
        phone=phone,
        address=address,
        is_active=bool(is_active),
    )
    Clients.save(new_client)

    return jsonify({
        "id": new_client.id,
        "name": new_client.name,
        "document": new_client.document,
        "email": new_client.email,
        "phone": new_client.phone,
        "address": new_client.address,
        "is_active": new_client.is_active,
    }), 201


@clients_bp.route("/clients/<int:client_id>", methods=["PUT"])
def put_clients(client_id):
    client = Clients.get_by_id(client_id)
    if not client:
        return jsonify({
            "success": False,
            "message": "Client not found"
        }), 404

    data = request.get_json() or {}
    name = data.get("name")
    document = data.get("document")
    email = data.get("email")
    phone = data.get("phone")
    address = data.get("address")
    is_active = data.get("is_active")
    errors = {}

    if name is not None:
        if not str(name).strip():
            errors["name"] = "name cannot be empty"
        else:
            client.name = str(name).strip()

    if document is not None:
        client.document = document

    if email is not None:
        email_clean = str(email).strip()
        if email_clean:
            existing_client = Clients.get_by_email(email_clean)
            if existing_client and existing_client.id != client.id:
                errors["email"] = "email must be unique"
            else:
                client.email = email_clean
        else:
            client.email = None

    if phone is not None:
        client.phone = phone

    if address is not None:
        client.address = address

    if is_active is not None:
        client.is_active = bool(is_active)

    if errors:
        return jsonify({
            "success": False,
            "message": "Validation errors",
            "validation-errors": errors
        }), 400

    session.commit()

    return jsonify({
        "id": client.id,
        "name": client.name,
        "document": client.document,
        "email": client.email,
        "phone": client.phone,
        "address": client.address,
        "is_active": client.is_active,
    }), 200


@clients_bp.route("/clients/<int:client_id>", methods=["DELETE"])
def delete_client(client_id):
    client = Clients.get_by_id(client_id)
    if not client:
        return jsonify({
            "success": False,
            "message": "Client not found"
        }), 404

    Clients.delete(client)
    return jsonify({
        "success": True,
        "message": "Client deleted successfully"
    }), 200