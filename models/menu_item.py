from extensions import db

class Menu(db.Model):
    __tablename__ = "menu"

    id = db.Column(db.Integer, primary_key=True)
    item_name = db.Column(db.String(100), nullable=False)
    price = db.Column(db.Integer, nullable=False)

    restaurant_id = db.Column(
        db.Integer,
        db.ForeignKey('restaurant.id')
    )