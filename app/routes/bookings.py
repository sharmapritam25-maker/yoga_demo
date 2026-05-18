from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify
from flask_login import login_required, current_user
from app import db
from app.models.booking import Booking, ClassEnrollment
from app.models.subscription import SubscriptionPlan
from app.models.yoga_class import YogaClass
from datetime import date, timedelta

bookings_bp = Blueprint('bookings', __name__)


@bookings_bp.route('/checkout', methods=['GET', 'POST'])
@login_required
def checkout():
    plans = SubscriptionPlan.query.filter_by(is_active=True).order_by(SubscriptionPlan.duration_days).all()
    classes = YogaClass.query.filter_by(is_active=True).order_by(
        YogaClass.time_of_day, YogaClass.start_time
    ).all()

    if request.method == 'POST':
        plan_id = request.form.get('plan_id', type=int)
        selected_class_ids = request.form.getlist('class_ids')
        payment_method = request.form.get('payment_method', 'mock_card')

        plan = SubscriptionPlan.query.get(plan_id)
        if not plan:
            flash('Invalid subscription plan selected.', 'danger')
            return redirect(url_for('bookings.checkout'))

        start = date.today()
        end = start + timedelta(days=plan.duration_days)

        booking = Booking(
            user_id=current_user.id,
            subscription_plan_id=plan_id,
            start_date=start,
            end_date=end,
            total_price=plan.price,
            payment_method=payment_method,
            payment_status='paid',
            status='active'
        )
        db.session.add(booking)
        db.session.flush()

        enrolled = []
        for class_id in selected_class_ids:
            yc = YogaClass.query.get(int(class_id))
            if yc:
                existing = ClassEnrollment.query.filter_by(
                    booking_id=booking.id, class_id=yc.id
                ).first()
                if not existing:
                    enroll = ClassEnrollment(booking_id=booking.id, class_id=yc.id)
                    db.session.add(enroll)
                    enrolled.append(yc.title)

        db.session.commit()
        flash(f'Booking confirmed! You are subscribed to the {plan.name} plan.', 'success')
        return redirect(url_for('bookings.confirmation', booking_id=booking.id))

    return render_template('bookings/checkout.html', plans=plans, classes=classes)


@bookings_bp.route('/bookings/confirmation/<int:booking_id>')
@login_required
def confirmation(booking_id):
    booking = Booking.query.filter_by(id=booking_id, user_id=current_user.id).first_or_404()
    return render_template('bookings/confirmation.html', booking=booking)


@bookings_bp.route('/bookings')
@login_required
def list_bookings():
    bookings = Booking.query.filter_by(user_id=current_user.id).order_by(
        Booking.created_at.desc()
    ).all()
    return jsonify([{
        'id': b.id, 'plan': b.plan.name, 'status': b.status,
        'start_date': str(b.start_date), 'end_date': str(b.end_date),
        'total_price': b.total_price
    } for b in bookings])


@bookings_bp.route('/bookings/<int:booking_id>')
@login_required
def booking_detail(booking_id):
    booking = Booking.query.filter_by(id=booking_id, user_id=current_user.id).first_or_404()
    return jsonify({
        'id': booking.id, 'plan': booking.plan.name, 'status': booking.status,
        'start_date': str(booking.start_date), 'end_date': str(booking.end_date),
        'total_price': booking.total_price, 'days_remaining': booking.days_remaining()
    })


@bookings_bp.route('/bookings/<int:booking_id>/cancel', methods=['POST', 'PUT'])
@login_required
def cancel_booking(booking_id):
    booking = Booking.query.filter_by(id=booking_id, user_id=current_user.id).first_or_404()
    booking.status = 'cancelled'
    db.session.commit()
    flash('Your subscription has been cancelled.', 'info')
    return redirect(url_for('main.dashboard'))
