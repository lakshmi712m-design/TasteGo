from extensions import db

class Order(db.Model):
    __tablename__ = "orders"

    id = db.Column(db.Integer, primary_key=True)
    customer_name = db.Column(db.String(100), nullable=False)
    item = db.Column(db.String(100), nullable=False)
    status = db.Column(db.String(50), default="Pending")