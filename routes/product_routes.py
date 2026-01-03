from flask import Blueprint, request, jsonify
from utils.db_utils import execute_query
from scraper import scrape_real_price

product_bp = Blueprint("product_bp", __name__, url_prefix="/api/products")


# List all products
@product_bp.route("", methods=["GET"])
def list_products():
    try:
        limit = int(request.args.get("limit", 50))
        offset = int(request.args.get("offset", 0))
        query = "SELECT product_id, name, platform, url, price FROM products LIMIT %s OFFSET %s"
        results = execute_query(query, (limit, offset))

        # Convert to list of dicts
        products = []
        for row in results:
            products.append({
                "product_id": row[0],
                "name": row[1],
                "platform": row[2],
                "url": row[3],
                "price": float(row[4]) if row[4] is not None else None
            })

        return jsonify(products)

    except Exception as e:
        print("❌ List products error:", e)
        return jsonify({"error": str(e)}), 500


# Add a new product
@product_bp.route("", methods=["POST"])
def add_product():
    try:
        data = request.json
        name = data.get("name")
        url = data.get("url")
        platform = data.get("platform")

        try:
            price, scraped_name = scrape_real_price(url, platform)
        except Exception:
            price = None
            scraped_name = name or "Unknown Product"

        sql = """
            INSERT INTO products (name, platform, url, price)
            VALUES (%s, %s, %s, %s)
        """
        cursor = execute_query(sql, (scraped_name, platform, url, price), return_cursor=True)

        product_id = cursor.lastrowid  # ✅ THIS IS THE KEY FIX

        return jsonify({
            "product_id": product_id,
            "name": scraped_name,
            "platform": platform,
            "url": url,
            "price": price
        }), 201

    except Exception as e:
        return jsonify({"error": str(e)}), 500

    
@product_bp.route('/<int:product_id>', methods=['DELETE'])
def delete_product(product_id):
    try:
        sql = "DELETE FROM products WHERE product_id = %s"
        affected_rows = execute_query(sql, (product_id,))
        if affected_rows == 0:
            return jsonify({'error': 'Product not found'}), 404
        return jsonify({'message': 'Deleted'}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500
