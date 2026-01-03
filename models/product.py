# models/product.py
from db import db

class Product(db.Model):
    __tablename__ = "products"

    product_id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(255))
    platform = db.Column(db.String(50))   # 'amazon' or 'flipkart'
    url = db.Column(db.Text)
    price = db.Column(db.Numeric(10, 2))

    price_history = db.relationship(
        "PriceHistory", backref="product", lazy=True, cascade="all, delete-orphan"
    )
    alerts = db.relationship(
        "Alert", backref="product", lazy=True, cascade="all, delete-orphan"
    )

    def to_dict(self, include_history=False):
        data = {
            "product_id": self.product_id,
            "name": self.name,
            "platform": self.platform,
            "url": self.url,
            "price": float(self.price) if self.price is not None else None,
        }
        if include_history:
            data["price_history"] = [h.to_dict() for h in self.price_history]
        return data
