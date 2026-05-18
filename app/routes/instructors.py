from flask import Blueprint, render_template, jsonify
from app.models.instructor import Instructor
from app.models.yoga_class import YogaClass

instructors_bp = Blueprint('instructors', __name__)


@instructors_bp.route('/instructors')
def list_instructors():
    instructors = Instructor.query.filter_by(is_active=True).all()
    return render_template('instructors/list.html', instructors=instructors)


@instructors_bp.route('/instructors/<int:instructor_id>')
def instructor_detail(instructor_id):
    instructor = Instructor.query.get_or_404(instructor_id)
    classes = YogaClass.query.filter_by(instructor_id=instructor_id, is_active=True).all()
    return render_template('instructors/detail.html', instructor=instructor, classes=classes)


@instructors_bp.route('/instructors/<int:instructor_id>/classes')
def instructor_classes(instructor_id):
    instructor = Instructor.query.get_or_404(instructor_id)
    classes = YogaClass.query.filter_by(instructor_id=instructor_id, is_active=True).all()
    return jsonify([{
        'id': c.id, 'title': c.title, 'class_type': c.class_type,
        'time_of_day': c.time_of_day, 'start_time': c.start_time
    } for c in classes])
