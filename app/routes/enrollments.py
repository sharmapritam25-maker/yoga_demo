from flask import Blueprint, request, jsonify, redirect, url_for, flash
from flask_login import login_required, current_user
from app import db
from app.models.booking import Booking, ClassEnrollment
from app.models.yoga_class import YogaClass

enrollments_bp = Blueprint('enrollments', __name__)


@enrollments_bp.route('/enrollments', methods=['POST'])
@login_required
def create_enrollment():
    class_id = request.form.get('class_id', type=int) or request.json.get('class_id')
    booking_id = request.form.get('booking_id', type=int) or request.json.get('booking_id')

    booking = Booking.query.filter_by(id=booking_id, user_id=current_user.id).first()
    if not booking or not booking.is_active():
        return jsonify({'error': 'No active booking found'}), 400

    yoga_class = YogaClass.query.get(class_id)
    if not yoga_class:
        return jsonify({'error': 'Class not found'}), 404

    if yoga_class.spots_left() <= 0:
        return jsonify({'error': 'Class is full'}), 400

    existing = ClassEnrollment.query.filter_by(booking_id=booking_id, class_id=class_id).first()
    if existing:
        return jsonify({'error': 'Already enrolled in this class'}), 400

    enrollment = ClassEnrollment(booking_id=booking_id, class_id=class_id)
    db.session.add(enrollment)
    db.session.commit()

    return jsonify({'message': 'Enrolled successfully', 'enrollment_id': enrollment.id}), 201


@enrollments_bp.route('/enrollments')
@login_required
def list_enrollments():
    bookings = Booking.query.filter_by(user_id=current_user.id).all()
    booking_ids = [b.id for b in bookings]
    enrollments = ClassEnrollment.query.filter(
        ClassEnrollment.booking_id.in_(booking_ids)
    ).all()
    return jsonify([{
        'id': e.id,
        'class_id': e.class_id,
        'class_title': e.yoga_class.title,
        'booking_id': e.booking_id,
        'attendance_status': e.attendance_status
    } for e in enrollments])


@enrollments_bp.route('/enrollments/<int:enrollment_id>', methods=['DELETE', 'POST'])
@login_required
def delete_enrollment(enrollment_id):
    enrollment = ClassEnrollment.query.get_or_404(enrollment_id)
    booking = Booking.query.filter_by(id=enrollment.booking_id, user_id=current_user.id).first()
    if not booking:
        return jsonify({'error': 'Unauthorized'}), 403

    db.session.delete(enrollment)
    db.session.commit()

    if request.method == 'POST':
        flash('Class removed from your schedule.', 'info')
        return redirect(url_for('main.dashboard'))

    return jsonify({'message': 'Enrollment cancelled'}), 200
