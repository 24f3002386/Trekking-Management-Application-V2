import os
import json
import redis
from flask import Blueprint, Response, request, jsonify, send_file
from celery.result import AsyncResult
from extensions import db, redis_client, clear_trek_cache, CACHE_TTL
from models import Trek, Booking
from utils import role_required, current_user
from celery_app import celery_app
import config

user_bp = Blueprint('user', __name__)


@user_bp.route('/treks', methods=['GET'])
@role_required('user')
def browse_treks():
    """Search and filter treks. The result is cached in Redis for 60 seconds."""
    key = 'treks:' + request.query_string.decode()
    try:
        cached = redis_client.get(key)
    except redis.RedisError:
        cached = None
    if cached is not None:
        return Response(cached, mimetype='application/json')

    query = Trek.query.filter(Trek.status.in_(['Approved', 'Open', 'Closed']))
    search = request.args.get('q', '')
    query = query.filter(Trek.name.ilike('%' + search + '%'))
    if request.args.get('difficulty'):
        query = query.filter_by(difficulty=request.args['difficulty'])
    if request.args.get('location'):
        query = query.filter(Trek.location.ilike('%' + request.args['location'] + '%'))
    if request.args.get('max_duration'):
        query = query.filter(Trek.duration <= int(request.args['max_duration']))

    payload = json.dumps([t.to_dict() for t in query.all()])
    try:
        redis_client.setex(key, CACHE_TTL, payload)
    except redis.RedisError:
        pass
    return Response(payload, mimetype='application/json')


@user_bp.route('/bookings', methods=['POST'])
@role_required('user')
def book_trek():
    user = current_user()
    trek = db.session.get(Trek, (request.get_json() or {}).get('trek_id'))
    if trek is None:
        return jsonify({'error': 'Trek not found'}), 404

    if trek.status != 'Open':
        return jsonify({'error': 'Booking is allowed only for open treks'}), 400
    if Booking.query.filter_by(user_id=user.id, trek_id=trek.id, status='Booked').first():
        return jsonify({'error': 'You have already booked this trek'}), 400

    # Claim the slot with one conditional UPDATE, so two users can never take the last slot
    claimed = (Trek.query.filter(Trek.id == trek.id, Trek.status == 'Open', Trek.slots > 0)
               .update({Trek.slots: Trek.slots - 1}, synchronize_session=False))
    if not claimed:
        db.session.rollback()
        return jsonify({'error': 'No slots left for this trek'}), 400

    db.session.add(Booking(user_id=user.id, trek_id=trek.id))
    db.session.commit()
    clear_trek_cache()
    return jsonify({'message': 'Trek booked successfully'}), 201


@user_bp.route('/bookings', methods=['GET'])
@role_required('user')
def my_bookings():
    bookings = Booking.query.filter_by(user_id=current_user().id).order_by(Booking.id.desc()).all()
    return jsonify([b.to_dict() for b in bookings])


@user_bp.route('/bookings/<int:booking_id>/cancel', methods=['PUT'])
@role_required('user')
def cancel_booking(booking_id):
    booking = db.get_or_404(Booking, booking_id)
    if booking.user_id != current_user().id:
        return jsonify({'error': 'This is not your booking'}), 403
    if booking.status != 'Booked' or booking.trek.status == 'Started':
        return jsonify({'error': 'This booking cannot be cancelled'}), 400

    booking.status = 'Cancelled'
    booking.trek.slots += 1
    db.session.commit()
    clear_trek_cache()
    return jsonify({'message': 'Booking cancelled'})


# ---------- Export booking history as CSV (Celery job) ----------

@user_bp.route('/export', methods=['POST'])
@role_required('user')
def start_export():
    task = celery_app.send_task('tasks.export_bookings', args=[current_user().id])
    return jsonify({'task_id': task.id})


@user_bp.route('/export/<task_id>', methods=['GET'])
@role_required('user')
def export_status(task_id):
    result = AsyncResult(task_id, app=celery_app)
    return jsonify({'state': result.state})


@user_bp.route('/export/<task_id>/download', methods=['GET'])
@role_required('user')
def download_export(task_id):
    filename = AsyncResult(task_id, app=celery_app).result
    # a user can download only their own file (file name starts with their user id)
    if not filename or not filename.startswith('user_' + str(current_user().id) + '_'):
        return jsonify({'error': 'This is not your file'}), 403
    return send_file(os.path.join(config.EXPORT_FOLDER, filename), as_attachment=True)
