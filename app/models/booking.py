from app import db
from datetime import datetime, date


class Booking(db.Model):
    __tablename__ = 'bookings'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    subscription_plan_id = db.Column(db.Integer, db.ForeignKey('subscription_plans.id'), nullable=False)
    start_date = db.Column(db.Date, nullable=False, default=date.today)
    end_date = db.Column(db.Date, nullable=False)
    status = db.Column(db.String(32), default='active')  # active, cancelled, expired
    total_price = db.Column(db.Float, nullable=False)
    payment_method = db.Column(db.String(64), default='mock_payment')
    payment_status = db.Column(db.String(32), default='paid')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    enrollments = db.relationship('ClassEnrollment', backref='booking', lazy='dynamic')

    def is_active(self):
        return self.status == 'active' and self.end_date >= date.today()

    def days_remaining(self):
        if not self.is_active():
            return 0
        return (self.end_date - date.today()).days

    def __repr__(self):
        return f'<Booking {self.id} user={self.user_id}>'


class ClassEnrollment(db.Model):
    __tablename__ = 'class_enrollments'

    id = db.Column(db.Integer, primary_key=True)
    booking_id = db.Column(db.Integer, db.ForeignKey('bookings.id'), nullable=False)
    class_id = db.Column(db.Integer, db.ForeignKey('yoga_classes.id'), nullable=False)
    enrolled_at = db.Column(db.DateTime, default=datetime.utcnow)
    attendance_status = db.Column(db.String(32), default='enrolled')  # enrolled, attended, missed

    __table_args__ = (
        db.UniqueConstraint('booking_id', 'class_id', name='unique_booking_class'),
    )

    def __repr__(self):
        return f'<ClassEnrollment booking={self.booking_id} class={self.class_id}>'
