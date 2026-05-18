from flask import Blueprint, request, jsonify, redirect, url_for, flash
from flask_login import login_required, current_user
from app import db
from app.models.rating import ClassRating
from app.models.yoga_class import YogaClass

ratings_bp = Blueprint('ratings', __name__)


@ratings_bp.route('/ratings', methods=['POST'])
@login_required
def create_rating():
    class_id = request.form.get('class_id', type=int)
    rating_val = request.form.get('rating', type=int)
    comment = request.form.get('comment', '').strip()

    if not class_id or not rating_val:
        flash('Please select a rating.', 'danger')
        return redirect(request.referrer or url_for('classes.list_classes'))

    if rating_val < 1 or rating_val > 5:
        flash('Rating must be between 1 and 5.', 'danger')
        return redirect(request.referrer or url_for('classes.list_classes'))

    yoga_class = YogaClass.query.get_or_404(class_id)
    existing = ClassRating.query.filter_by(user_id=current_user.id, class_id=class_id).first()
    if existing:
        existing.rating = rating_val
        existing.comment = comment
        flash('Your review has been updated.', 'success')
    else:
        rating = ClassRating(
            user_id=current_user.id,
            class_id=class_id,
            rating=rating_val,
            comment=comment
        )
        db.session.add(rating)
        flash('Thank you for your review!', 'success')

    db.session.commit()
    return redirect(url_for('classes.class_detail', class_id=class_id))


@ratings_bp.route('/ratings/class/<int:class_id>')
def class_ratings(class_id):
    ratings = ClassRating.query.filter_by(class_id=class_id).all()
    return jsonify([{
        'id': r.id, 'rating': r.rating, 'comment': r.comment,
        'user': r.user.name or r.user.username,
        'created_at': r.created_at.strftime('%B %d, %Y')
    } for r in ratings])
