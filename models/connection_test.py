from extensions import db

class ConnectionTest(db.Model):
    __tablename__ = "connection_test"

    id = db.Column(db.Integer, primary_key=True)
    status = db.Column(db.String(50), nullable=False)