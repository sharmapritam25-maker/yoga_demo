from app import db


class Instructor(db.Model):
    __tablename__ = 'instructors'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(128), nullable=False)
    bio = db.Column(db.Text)
    specialization = db.Column(db.String(256))
    rating = db.Column(db.Float, default=5.0)
    image_url = db.Column(db.String(256))
    experience_years = db.Column(db.Integer, default=1)
    certifications = db.Column(db.String(512))
    is_active = db.Column(db.Boolean, default=True)

    classes = db.relationship('YogaClass', backref='instructor', lazy='dynamic')

    def avg_rating(self):
        from .rating import ClassRating
        from .yoga_class import YogaClass
        class_ids = [c.id for c in self.classes.all()]
        if not class_ids:
            return self.rating
        ratings = ClassRating.query.filter(ClassRating.class_id.in_(class_ids)).all()
        if not ratings:
            return self.rating
        return round(sum(r.rating for r in ratings) / len(ratings), 1)

    def __repr__(self):
        return f'<Instructor {self.name}>'
