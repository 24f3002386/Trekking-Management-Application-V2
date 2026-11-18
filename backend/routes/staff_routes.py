from flask import Blueprint, request, jsonify
from extensions import db, clear_trek_cache
from models import Trek, Booking
from utils import role_required, current_user

staff_bp = Blueprint('staff', __name__)


def get_my_trek(trek_id):
    """Return the trek only if it is assigned to the logged in staff."""
    trek = db.get_or_404(Trek, trek_id)
    if trek.staff_id != current_user().id:
        return None
    return trek


@staff_bp.route('/treks', methods=['GET'])
@role_required('staff')
def my_treks():
    treks = Trek.query.filter_by(staff_id=current_user().id).all()
    return jsonify([t.to_dict() for t in treks])


@staff_bp.route('/treks/<int:trek_id>', methods=['PUT'])
@role_required('staff')
def update_trek(trek_id):
    """Update available slots and Open / Closed status."""
    trek = get_my_trek(trek_id)
    if not trek:
        return jsonify({'error': 'This trek is not assigned to you'}), 403
    if trek.status in ['Started', 'Completed']:
        return jsonify({'error': 'Trek is already ' + trek.status}), 400

    data = request.get_json()
    if data['status'] not in ['Open', 'Closed']:
        return jsonify({'error': 'Status must be Open or Closed'}), 400

    trek.slots = int(data['slots'])
    trek.status = data['status']
    db.session.commit()
    clear_trek_cache()
    return jsonify({'message': 'Trek updated'})


@staff_bp.route('/treks/<int:trek_id>/participants', methods=['GET'])
@role_required('staff')
def participants(trek_id):
    trek = get_my_trek(trek_id)
    if not trek:
        return jsonify({'error': 'This trek is not assigned to you'}), 403

    booked = [b for b in trek.bookings if b.status == 'Booked']
    return jsonify({'trek': trek.to_dict(), 'participants': [b.to_dict() for b in booked]})


@staff_bp.route('/treks/<int:trek_id>/start', methods=['PUT'])
@role_required('staff')
def start_trek(trek_id):
    trek = get_my_trek(trek_id)
    if not trek:
        return jsonify({'error': 'This trek is not assigned to you'}), 403
    if trek.status not in ['Approved', 'Open', 'Closed']:
        return jsonify({'error': 'This trek cannot be started'}), 400

    trek.status = 'Started'
    db.session.commit()
    clear_trek_cache()
    return jsonify({'message': 'Trek marked as started'})


@staff_bp.route('/treks/<int:trek_id>/complete', methods=['PUT'])
@role_required('staff')
def complete_trek(trek_id):
    trek = get_my_trek(trek_id)
    if not trek:
        return jsonify({'error': 'This trek is not assigned to you'}), 403
    if trek.status != 'Started':
        return jsonify({'error': 'Only a started trek can be completed'}), 400

    trek.status = 'Completed'
    for booking in trek.bookings:
        if booking.status == 'Booked':
            booking.status = 'Completed'
    db.session.commit()
    clear_trek_cache()
    return jsonify({'message': 'Trek marked as completed'})


@staff_bp.route('/bookings/<int:booking_id>/remove', methods=['PUT'])
@role_required('staff')
def remove_participant(booking_id):
    """Remove a participant from the trek (booking is cancelled, slot is freed)."""
    booking = db.get_or_404(Booking, booking_id)
    if booking.trek.staff_id != current_user().id:
        return jsonify({'error': 'This trek is not assigned to you'}), 403
    if booking.status != 'Booked':
        return jsonify({'error': 'Booking is not active'}), 400

    booking.status = 'Cancelled'
    booking.trek.slots += 1
    db.session.commit()
    clear_trek_cache()
    return jsonify({'message': 'Participant removed'})
