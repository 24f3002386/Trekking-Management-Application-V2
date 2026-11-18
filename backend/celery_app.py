from celery import Celery
from celery.schedules import crontab
import config

celery_app = Celery('tma', broker=config.CELERY_BROKER_URL,
                    backend=config.CELERY_RESULT_BACKEND)

celery_app.conf.timezone = 'Asia/Kolkata'
celery_app.conf.beat_schedule = {
    # every day at 8:00 AM
    'daily-reminders': {
        'task': 'tasks.send_daily_reminders',
        'schedule': crontab(hour=8, minute=0),
    },
    # 1st day of every month at 9:00 AM
    'monthly-report': {
        'task': 'tasks.send_monthly_report',
        'schedule': crontab(day_of_month=1, hour=9, minute=0),
    },
}
