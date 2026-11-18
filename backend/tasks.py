import csv
import os
from datetime import date, timedelta
from sqlalchemy import func
from celery_app import celery_app
from app import app as flask_app
from extensions import db
from models import User, Trek, Booking
from utils import send_email
import config


@celery_app.task(name='tasks.send_daily_reminders')
def send_daily_reminders():
    """Email every user whose booked trek starts within the next 3 days."""
    with flask_app.app_context():
        today = date.today()
        last_day = today + timedelta(days=3)
        bookings = Booking.query.join(Trek).filter(
            Booking.status == 'Booked',
            Trek.start_date >= today, Trek.start_date <= last_day).all()

        for booking in bookings:
            html = ('<h3>Hello ' + booking.user.name + ',</h3>'
                    '<p>Your trek <b>' + booking.trek.name + '</b> at ' + booking.trek.location +
                    ' starts on <b>' + str(booking.trek.start_date) + '</b>.</p>'
                    '<p>Instructions: carry ID proof, water, snacks and good trekking shoes.</p>')
            send_email(booking.user.email, 'Trek reminder: ' + booking.trek.name, html)
    return 'Reminders sent'


@celery_app.task(name='tasks.send_monthly_report')
def send_monthly_report():
    """Email the admin an HTML report of last month's trekking activity."""
    with flask_app.app_context():
        first_of_this_month = date.today().replace(day=1)
        last_month_end = first_of_this_month - timedelta(days=1)
        last_month_start = last_month_end.replace(day=1)

        completed_treks = Trek.query.filter(
            Trek.status == 'Completed',
            Trek.start_date >= last_month_start, Trek.start_date <= last_month_end).all()
        trek_ids = [t.id for t in completed_treks]

        participants = db.session.query(func.count(func.distinct(Booking.user_id))).filter(
            Booking.trek_id.in_(trek_ids), Booking.status == 'Completed').scalar()

        popular = db.session.query(Trek.name, func.count(Booking.id)).join(Booking).filter(
            Booking.trek_id.in_(trek_ids), Booking.status == 'Completed').group_by(
            Trek.id).order_by(func.count(Booking.id).desc()).limit(3).all()

        rows = ''.join('<li>' + name + ' - ' + str(count) + ' participants</li>' for name, count in popular)
        html = ('<h2>Monthly Trekking Report (' + last_month_start.strftime('%B %Y') + ')</h2>'
                '<p>Treks conducted: <b>' + str(len(completed_treks)) + '</b></p>'
                '<p>Users participated: <b>' + str(participants) + '</b></p>'
                '<h3>Popular treks</h3><ul>' + rows + '</ul>')

        admin = User.query.filter_by(role='admin').first()
        send_email(admin.email, 'Monthly Trekking Report', html)
    return 'Report sent'


@celery_app.task(name='tasks.export_bookings')
def export_bookings(user_id):
    """Create a CSV file with the booking history of one user."""
    with flask_app.app_context():
        bookings = Booking.query.filter_by(user_id=user_id).all()

        os.makedirs(config.EXPORT_FOLDER, exist_ok=True)
        filename = 'user_' + str(user_id) + '_bookings.csv'
        with open(os.path.join(config.EXPORT_FOLDER, filename), 'w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(['User ID', 'Trek Name', 'Location', 'Booking Status', 'Start Date', 'End Date'])
            for b in bookings:
                data = b.to_dict()
                writer.writerow([user_id, data['trek_name'], data['location'],
                                 data['status'], data['start_date'], data['end_date']])

    return filename
