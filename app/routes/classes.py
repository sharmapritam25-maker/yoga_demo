from flask import Blueprint, render_template, request, jsonify, abort
from app.models.yoga_class import YogaClass
from app.models.instructor import Instructor
from app.models.rating import ClassRating

classes_bp = Blueprint('classes', __name__)


@classes_bp.route('/classes')
def list_classes():
    query = YogaClass.query.filter_by(is_active=True)

    time_filter = request.args.get('time')
    type_filter = request.args.get('type')
    difficulty = request.args.get('difficulty')
    instructor_id = request.args.get('instructor')
    search = request.args.get('search', '').strip()
    day_filter = request.args.get('day')

    if time_filter in ('morning', 'evening'):
        query = query.filter_by(time_of_day=time_filter)
    if type_filter:
        query = query.filter(YogaClass.class_type.ilike(f'%{type_filter}%'))
    if difficulty:
        query = query.filter_by(difficulty=difficulty)
    if instructor_id:
        query = query.filter_by(instructor_id=instructor_id)
    if search:
        query = query.filter(
            YogaClass.title.ilike(f'%{search}%') |
            YogaClass.description.ilike(f'%{search}%') |
            YogaClass.class_type.ilike(f'%{search}%')
        )
    if day_filter:
        query = query.filter(
            (YogaClass.day_of_week == day_filter) | (YogaClass.day_of_week == 'Daily')
        )

    classes = query.order_by(YogaClass.time_of_day, YogaClass.start_time).all()
    instructors = Instructor.query.filter_by(is_active=True).all()
    class_types = ['Hatha', 'Vinyasa', 'Ashtanga', 'Yin', 'Restorative', 'Power', 'Kundalini']
    days = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']

    return render_template('classes/list.html',
                           classes=classes,
                           instructors=instructors,
                           class_types=class_types,
                           days=days,
                           filters={
                               'time': time_filter, 'type': type_filter,
                               'difficulty': difficulty, 'instructor': instructor_id,
                               'search': search, 'day': day_filter
                           })


@classes_bp.route('/classes/morning')
def morning_classes():
    classes = YogaClass.query.filter_by(is_active=True, time_of_day='morning').all()
    return render_template('classes/list.html', classes=classes, active_filter='morning')


@classes_bp.route('/classes/evening')
def evening_classes():
    classes = YogaClass.query.filter_by(is_active=True, time_of_day='evening').all()
    return render_template('classes/list.html', classes=classes, active_filter='evening')


@classes_bp.route('/classes/<int:class_id>')
def class_detail(class_id):
    yoga_class = YogaClass.query.get_or_404(class_id)
    ratings = ClassRating.query.filter_by(class_id=class_id).order_by(ClassRating.created_at.desc()).all()
    related = YogaClass.query.filter(
        YogaClass.class_type == yoga_class.class_type,
        YogaClass.id != class_id,
        YogaClass.is_active == True
    ).limit(3).all()
    return render_template('classes/detail.html',
                           yoga_class=yoga_class,
                           ratings=ratings,
                           related=related)


@classes_bp.route('/api/classes')
def api_classes():
    classes = YogaClass.query.filter_by(is_active=True).all()
    return jsonify([{
        'id': c.id, 'title': c.title, 'class_type': c.class_type,
        'time_of_day': c.time_of_day, 'start_time': c.start_time,
        'duration': c.duration, 'difficulty': c.difficulty,
        'spots_left': c.spots_left(), 'avg_rating': c.avg_rating(),
        'instructor': c.instructor.name
    } for c in classes])
