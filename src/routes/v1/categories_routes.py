from flask import Blueprint, jsonify, request
from src.models import session
from src.models.categories import Categories

categories_bp = Blueprint("categories", __name__)


@categories_bp.route("/categories", methods=["GET"])
def get_categories():
    categories = Categories.get_all()
    return jsonify([
        {
            "id": category.id,
            "name": category.name,
            "description": category.description,
        }
        for category in categories
    ]), 200


@categories_bp.route("/categories/<int:category_id>", methods=["GET"])
def get_category_by_id(category_id):
    category = Categories.get_by_id(category_id)
    if not category:
        return jsonify({
            "success": False,
            "message": "Category not found"
        }), 404

    return jsonify({
        "id": category.id,
        "name": category.name,
        "description": category.description,
    }), 200


@categories_bp.route("/categories", methods=["POST"])
def post_categories():
    data = request.get_json() or {}
    name = data.get("name")
    description = data.get("description")

    errors = {}

    if not name or not str(name).strip():
        errors["name"] = "name is required"
    else:
        existing_category = Categories.get_by_name(name.strip())
        if existing_category:
            errors["name"] = "name must be unique"

    if errors:
        return jsonify({
            "success": False,
            "message": "Missing or invalid fields",
            "validation-errors": errors
        }), 400

    new_category = Categories(
        name=name.strip(),
        description=description
    )
    Categories.save(new_category)

    return jsonify({
        "id": new_category.id,
        "name": new_category.name,
        "description": new_category.description,
    }), 201


@categories_bp.route("/categories/<int:category_id>", methods=["PUT"])
def put_categories(category_id):
    category = Categories.get_by_id(category_id)
    if not category:
        return jsonify({
            "success": False,
            "message": "Category not found"
        }), 404

    data = request.get_json() or {}
    name = data.get("name")
    description = data.get("description")
    errors = {}

    if name is not None:
        if not str(name).strip():
            errors["name"] = "name cannot be empty"
        else:
            existing_category = Categories.get_by_name(name.strip())
            if existing_category and existing_category.id != category.id:
                errors["name"] = "name must be unique"
            else:
                category.name = name.strip()

    if description is not None:
        category.description = description

    if errors:
        return jsonify({
            "success": False,
            "message": "Validation errors",
            "validation-errors": errors
        }), 400

    session.commit()

    return jsonify({
        "id": category.id,
        "name": category.name,
        "description": category.description,
    }), 200


@categories_bp.route("/categories/<int:category_id>", methods=["DELETE"])
def delete_category(category_id):
    category = Categories.get_by_id(category_id)
    if not category:
        return jsonify({
            "success": False,
            "message": "Category not found"
        }), 404

    Categories.delete(category)
    return jsonify({
        "success": True,
        "message": "Category deleted successfully"
    }), 200