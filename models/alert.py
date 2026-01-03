# models/alert.py
from db import db

class Alert(db.Model):
    __tablename__ = "alerts"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer)  # dummy for now
    product_id = db.Column(
        db.Integer, db.ForeignKey("products.product_id"), nullable=True
    )
    target_price = db.Column(db.Numeric(10, 2))

    def to_dict(self):
        return {
            "id": self.id,
            "user_id": self.user_id,
            "product_id": self.product_id,
            "target_price": float(self.target_price)
            if self.target_price is not None
            else None,
        }
