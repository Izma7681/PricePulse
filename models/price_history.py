# models/price_history.py
from db import db

class PriceHistory(db.Model):
    __tablename__ = "price_history"

    id = db.Column(db.Integer, primary_key=True)
    product_id = db.Column(
        db.Integer, db.ForeignKey("products.product_id"), nullable=True
    )
    price = db.Column(db.Numeric(10, 2))
    checked_at = db.Column(db.DateTime)

    def to_dict(self):
        return {
            "id": self.id,
            "product_id": self.product_id,
            "price": float(self.price) if self.price is not None else None,
            "checked_at": self.checked_at.isoformat() if self.checked_at else None,
        }
