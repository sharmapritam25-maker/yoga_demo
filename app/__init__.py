from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_wtf.csrf import CSRFProtect
from config import config

db = SQLAlchemy()
login_manager = LoginManager()
csrf = CSRFProtect()

login_manager.login_view = 'auth.login'
login_manager.login_message = 'Please log in to access this page.'
login_manager.login_message_category = 'warning'


def create_app(config_name='default'):
    app = Flask(__name__)
    app.config.from_object(config[config_name])

    db.init_app(app)
    login_manager.init_app(app)
    csrf.init_app(app)

    from app.routes.auth import auth_bp
    from app.routes.classes import classes_bp
    from app.routes.instructors import instructors_bp
    from app.routes.subscriptions import subscriptions_bp
    from app.routes.bookings import bookings_bp
    from app.routes.enrollments import enrollments_bp
    from app.routes.ratings import ratings_bp
    from app.routes.main import main_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(classes_bp)
    app.register_blueprint(instructors_bp)
    app.register_blueprint(subscriptions_bp)
    app.register_blueprint(bookings_bp)
    app.register_blueprint(enrollments_bp)
    app.register_blueprint(ratings_bp)
    app.register_blueprint(main_bp)

    return app
