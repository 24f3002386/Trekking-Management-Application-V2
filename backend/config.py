import os
from datetime import timedelta

BASE_DIR = os.path.abspath(os.path.dirname(__file__))


SQLALCHEMY_DATABASE_URI = 'sqlite:///tma.db'


JWT_SECRET_KEY = os.environ.get('JWT_SECRET_KEY', 'change-this-secret-key')
JWT_ACCESS_TOKEN_EXPIRES = timedelta(hours=8)


REDIS_URL = 'redis://localhost:6379/0'


CELERY_BROKER_URL = 'redis://localhost:6379/1'
CELERY_RESULT_BACKEND = 'redis://localhost:6379/2'


MAIL_HOST = 'localhost'
MAIL_PORT = 1025
MAIL_SENDER = 'tma@trekking.local'


ADMIN_NAME = 'Admin'
ADMIN_EMAIL = 'admin@tma.com'
ADMIN_PASSWORD = 'admin123'


EXPORT_FOLDER = os.path.join(BASE_DIR, 'exports')
