from flask import Flask
from werkzeug.security import generate_password_hash
from extensions import db, jwt
from models import User
from routes.auth_routes import auth_bp
from routes.admin_routes import admin_bp
from routes.staff_routes import staff_bp
from routes.user_routes import user_bp
import config


def register_cors(app):
    """Allow the Vue frontend (another port) to call the API. Set with plain Flask, no extra library."""
    @app.after_request
    def add_cors_headers(response):
        response.headers['Access-Control-Allow-Origin'] = '*'
        response.headers['Access-Control-Allow-Headers'] = 'Content-Type, Authorization'
        response.headers['Access-Control-Allow-Methods'] = 'GET, POST, PUT, DELETE, OPTIONS'
        return response


def create_app():
    app = Flask(__name__)
    app.config.from_object(config)
    register_cors(app)

    db.init_app(app)
    jwt.init_app(app)

    app.register_blueprint(auth_bp, url_prefix='/api')
    app.register_blueprint(admin_bp, url_prefix='/api/admin')
    app.register_blueprint(staff_bp, url_prefix='/api/staff')
    app.register_blueprint(user_bp, url_prefix='/api/user')

    # Create tables and the one and only admin (no admin registration allowed)
    with app.app_context():
        db.create_all()
        if not User.query.filter_by(role='admin').first():
            admin = User(name=config.ADMIN_NAME, email=config.ADMIN_EMAIL,
                         password_hash=generate_password_hash(config.ADMIN_PASSWORD),
                         role='admin')
            db.session.add(admin)
            db.session.commit()

    return app


app = create_app()

if __name__ == '__main__':
    app.run(debug=True, port=5000)