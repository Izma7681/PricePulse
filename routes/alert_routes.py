# routes/alert_routes.py
from flask import Blueprint, request, jsonify
from utils.db_utils import execute_query, execute_insert

alert_bp = Blueprint("alerts", __name__, url_prefix="/api/alerts")


@alert_bp.route("", methods=["GET"])
def list_alerts():
    query = """
        SELECT id, user_id, product_id, target_price 
        FROM alerts 
        ORDER BY id DESC
    """
    alerts = execute_query(query)
    for a in alerts:
        a["target_price"] = float(a["target_price"]) if a["target_price"] is not None else None
    return jsonify(alerts)


@alert_bp.route("", methods=["POST"])
def create_alert():
    data = request.get_json() or {}
    product_id = data.get("product_id")
    target_price = data.get("target_price")

    if not product_id or target_price is None:
        return jsonify({"error": "product_id and target_price are required"}), 400

    query = """
        INSERT INTO alerts (user_id, product_id, target_price) 
        VALUES (1, %s, %s)
    """
    alert_id = execute_insert(query, (product_id, target_price))
    
    return jsonify({
        "id": alert_id,
        "user_id": 1,
        "product_id": product_id,
        "target_price": float(target_price)
    }), 201
