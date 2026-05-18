from app import db


class SubscriptionPlan(db.Model):
    __tablename__ = 'subscription_plans'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(64), nullable=False)  # Weekly, Monthly, Quarterly, Yearly
    duration_days = db.Column(db.Integer, nullable=False)  # 7, 30, 90, 365
    price = db.Column(db.Float, nullable=False)
    original_price = db.Column(db.Float)
    discount_percent = db.Column(db.Integer, default=0)
    max_classes_per_week = db.Column(db.Integer, default=None)  # None = unlimited
    description = db.Column(db.Text)
    features = db.Column(db.Text)  # JSON string of feature list
    is_popular = db.Column(db.Boolean, default=False)
    is_active = db.Column(db.Boolean, default=True)

    bookings = db.relationship('Booking', backref='plan', lazy='dynamic')

    def price_per_day(self):
        return round(self.price / self.duration_days, 2)

    def savings(self):
        if self.original_price:
            return round(self.original_price - self.price, 2)
        return 0

    def __repr__(self):
        return f'<SubscriptionPlan {self.name}>'
