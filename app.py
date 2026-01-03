# app.py
from flask import Flask
from flask_cors import CORS
from db import db  # Your mysql.connector connection
from routes.product_routes import product_bp
from routes.alert_routes import alert_bp

def create_app():
    app = Flask(__name__)
    CORS(app)

    app.register_blueprint(product_bp)
    app.register_blueprint(alert_bp)

    @app.route("/api/health")
    def health():
        return {"status": "ok", "db": "connected"}

    return app

if __name__ == "__main__":
    app = create_app()
    app.run(debug=True, host="0.0.0.0", port=5000)
