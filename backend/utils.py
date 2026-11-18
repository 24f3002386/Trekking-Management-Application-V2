import smtplib
from datetime import date
from email.mime.text import MIMEText
from functools import wraps
from flask import jsonify
from flask_jwt_extended import verify_jwt_in_request, get_jwt_identity
from extensions import db
from models import User
import config

DIFFICULTIES = ('Easy', 'Moderate', 'Hard')


def current_user():
    """Return the logged in user (from the JWT token)."""
    return db.session.get(User, int(get_jwt_identity()))


def role_required(role):
    """Allow only logged in, non-blacklisted users having the given role."""
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            verify_jwt_in_request()
            user = current_user()
            if user is None:
                return jsonify({'error': 'User not found'}), 401
            if user.status == 'blacklisted':
                return jsonify({'error': 'Your account is blacklisted'}), 403
            if user.role != role:
                return jsonify({'error': 'You are not allowed to do this'}), 403
            return func(*args, **kwargs)
        return wrapper
    return decorator


def validate_trek(data):
    """Return an error message if the trek data is invalid, otherwise None."""
    required = ['name', 'location', 'difficulty', 'duration', 'slots', 'start_date']
    if any(str(data.get(field, '')).strip() == '' for field in required):
        return 'All trek fields are required'
    if data['difficulty'] not in DIFFICULTIES:
        return 'Difficulty must be Easy, Moderate or Hard'
    try:
        if int(data['duration']) < 1:
            return 'Duration must be at least 1 day'
        if int(data['slots']) < 0:
            return 'Available slots cannot be negative'
        date.fromisoformat(data['start_date'])
    except (TypeError, ValueError):
        return 'Duration, slots or start date is invalid'
    return None


def send_email(to, subject, html):
    """Send an HTML email through the local SMTP server (MailHog)."""
    message = MIMEText(html, 'html')
    message['Subject'] = subject
    message['From'] = config.MAIL_SENDER
    message['To'] = to
    with smtplib.SMTP(config.MAIL_HOST, config.MAIL_PORT) as server:
        server.send_message(message)