from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from app.models.yoga_class import YogaClass
from app.models.instructor import Instructor
from app.models.subscription import SubscriptionPlan
from app.models.booking import Booking, ClassEnrollment
from app.models.rating import ClassRating
from datetime import date

main_bp = Blueprint('main', __name__)


@main_bp.route('/')
def index():
    featured = YogaClass.query.filter_by(is_active=True).limit(6).all()
    instructors = Instructor.query.filter_by(is_active=True).limit(4).all()
    plans = SubscriptionPlan.query.filter_by(is_active=True).order_by(SubscriptionPlan.duration_days).all()
    morning_count = YogaClass.query.filter_by(is_active=True, time_of_day='morning').count()
    evening_count = YogaClass.query.filter_by(is_active=True, time_of_day='evening').count()
    return render_template('index.html',
                           featured=featured,
                           instructors=instructors,
                           plans=plans,
                           morning_count=morning_count,
                           evening_count=evening_count)


@main_bp.route('/dashboard')
@login_required
def dashboard():
    active_booking = current_user.get_active_subscription()
    all_bookings = Booking.query.filter_by(user_id=current_user.id).order_by(
        Booking.created_at.desc()
    ).all()
    upcoming_enrollments = []
    if active_booking:
        upcoming_enrollments = ClassEnrollment.query.filter_by(
            booking_id=active_booking.id
        ).all()

    rated_class_ids = [r.class_id for r in
                       ClassRating.query.filter_by(user_id=current_user.id).all()]

    return render_template('dashboard.html',
                           active_booking=active_booking,
                           all_bookings=all_bookings,
                           upcoming_enrollments=upcoming_enrollments,
                           rated_class_ids=rated_class_ids,
                           today=date.today())


@main_bp.route('/about')
def about():
    instructors = Instructor.query.filter_by(is_active=True).all()
    return render_template('about.html', instructors=instructors)


@main_bp.route('/faq')
def faq():
    return render_template('faq.html')


@main_bp.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        email = request.form.get('email', '').strip()
        subject = request.form.get('subject', '').strip()
        message = request.form.get('message', '').strip()
        if not all([name, email, message]):
            flash('Please fill in all required fields.', 'danger')
        else:
            print(f'[CONTACT FORM] From: {name} <{email}> | Subject: {subject}\n{message}')
            flash('Message sent! We will get back to you within 24 hours.', 'success')
            return redirect(url_for('main.contact'))
    return render_template('contact.html')
