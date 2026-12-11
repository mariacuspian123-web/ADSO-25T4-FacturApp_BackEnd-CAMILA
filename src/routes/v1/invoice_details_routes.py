from decimal import Decimal
from flask import Blueprint, jsonify, request
from src.models.invoice_details import InvoiceDetails

invoice_details_bp = Blueprint("invoice_details_bp", __name__)


def serialize_detail(detail):
    return {
        "id": detail.id,
        "invoice_id": detail.invoice_id,
        "product_id": detail.product_id,
        "quantity": detail.quantity,
        "unit_price": float(detail.unit_price) if detail.unit_price is not None else 0.0,
        "subtotal": float(detail.subtotal) if detail.subtotal is not None else 0.0,
    }


@invoice_details_bp.route("/invoice-details", methods=["GET"])
def get_invoice_details():
    invoice_id = request.args.get("invoice_id", type=int)
    if invoice_id is not None:
        details = InvoiceDetails.get_by_invoice_id(invoice_id)
    else:
        details = InvoiceDetails.get_all()
    return jsonify([serialize_detail(item) for item in details]), 200


@invoice_details_bp.route("/invoice-details/<int:detail_id>", methods=["GET"])
def get_invoice_detail_by_id(detail_id):
    detail = InvoiceDetails.get_by_id(detail_id)
    if not detail:
        return jsonify({"error": "Detalle de factura no encontrado"}), 404
    return jsonify(serialize_detail(detail)), 200


@invoice_details_bp.route("/invoice-details", methods=["POST"])
def create_invoice_detail():
    data = request.get_json() or {}
    required = ["invoice_id", "product_id", "quantity", "unit_price"]
    missing = [field for field in required if field not in data]
    if missing:
        return jsonify({"error": f"Faltan campos obligatorios: {', '.join(missing)}"}), 400

    detail = InvoiceDetails(
        invoice_id=int(data["invoice_id"]),
        product_id=int(data["product_id"]),
        quantity=int(data["quantity"]),
        unit_price=Decimal(str(data["unit_price"])),
        subtotal=Decimal("0.00"),
    )
    saved = InvoiceDetails.save(detail)
    return jsonify(serialize_detail(saved)), 201


@invoice_details_bp.route("/invoice-details/<int:detail_id>", methods=["PUT"])
def update_invoice_detail(detail_id):
    detail = InvoiceDetails.get_by_id(detail_id)
    if not detail:
        return jsonify({"error": "Detalle de factura no encontrado"}), 404

    data = request.get_json() or {}
    if "invoice_id" in data:
        detail.invoice_id = int(data["invoice_id"])
    if "product_id" in data:
        detail.product_id = int(data["product_id"])
    if "quantity" in data:
        detail.quantity = int(data["quantity"])
    if "unit_price" in data:
        detail.unit_price = Decimal(str(data["unit_price"]))

    updated = InvoiceDetails.save(detail)
    return jsonify(serialize_detail(updated)), 200


@invoice_details_bp.route("/invoice-details/<int:detail_id>", methods=["DELETE"])
def delete_invoice_detail(detail_id):
    detail = InvoiceDetails.get_by_id(detail_id)
    if not detail:
        return jsonify({"error": "Detalle de factura no encontrado"}), 404

    InvoiceDetails.delete(detail)
    return jsonify({"message": "Detalle de factura eliminado"}), 200