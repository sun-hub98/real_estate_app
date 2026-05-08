from models.user import db


class Property(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    price = db.Column(db.Integer, nullable=False)
    location = db.Column(db.String(200), nullable=False)
    owner_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    status = db.Column(db.String(20), nullable=False, default="pending")
    image = db.Column(db.String(200), nullable=True, default="default.jpg")
    description = db.Column(db.String(500), nullable=True)
    bedrooms = db.Column(db.Integer, nullable=True)
    property_type = db.Column(db.String(50), nullable=True, default="House")

    def __str__(self):
        return f"ID: {self.id} | {self.title} | Price: {self.price} | Location: {self.location} | Status: {self.status}"