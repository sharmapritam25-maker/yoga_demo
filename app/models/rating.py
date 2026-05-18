from app import db
from datetime import datetime


class ClassRating(db.Model):
    __tablename__ = 'class_ratings'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    class_id = db.Column(db.Integer, db.ForeignKey('yoga_classes.id'), nullable=False)
    rating = db.Column(db.Integer, nullable=False)  # 1-5
    comment = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    __table_args__ = (
        db.UniqueConstraint('user_id', 'class_id', name='unique_user_class_rating'),
    )

    def __repr__(self):
        return f'<ClassRating user={self.user_id} class={self.class_id} rating={self.rating}>'
