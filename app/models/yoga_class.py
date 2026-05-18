from app import db
from datetime import datetime


class YogaClass(db.Model):
    __tablename__ = 'yoga_classes'

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(128), nullable=False)
    description = db.Column(db.Text)
    class_type = db.Column(db.String(64))  # Hatha, Vinyasa, Ashtanga, Yin, etc.
    difficulty = db.Column(db.String(32), default='Beginner')  # Beginner, Intermediate, Advanced
    instructor_id = db.Column(db.Integer, db.ForeignKey('instructors.id'), nullable=False)
    time_of_day = db.Column(db.String(16), nullable=False)  # morning / evening
    start_time = db.Column(db.String(16))  # e.g. "07:00 AM"
    duration = db.Column(db.Integer, default=60)  # minutes
    capacity = db.Column(db.Integer, default=20)
    day_of_week = db.Column(db.String(16))  # Monday, Tuesday, etc. or Daily
    image_url = db.Column(db.String(256))
    is_active = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    enrollments = db.relationship('ClassEnrollment', backref='yoga_class', lazy='dynamic')
    ratings = db.relationship('ClassRating', backref='yoga_class', lazy='dynamic')

    def enrolled_count(self):
        from .booking import ClassEnrollment
        return ClassEnrollment.query.filter_by(class_id=self.id).count()

    def spots_left(self):
        return max(0, self.capacity - self.enrolled_count())

    def avg_rating(self):
        ratings = self.ratings.all()
        if not ratings:
            return 0
        return round(sum(r.rating for r in ratings) / len(ratings), 1)

    def rating_count(self):
        return self.ratings.count()

    def __repr__(self):
        return f'<YogaClass {self.title}>'
