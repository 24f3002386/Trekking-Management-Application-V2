from datetime import date
from flask import Blueprint, request, jsonify
from sqlalchemy import func
from werkzeug.security import generate_password_hash
from datetime import date as today_date
from sqlalchemy import or_
from extensions import db, clear_trek_cache
from models import User, Trek, Booking, StaffProfile
from utils import role_required, validate_trek

admin_bp = Blueprint('admin', __name__)


def search_filter(model, columns, term):
    """Match the text against the given columns, and against the ID when the search is a number."""
    conditions = [column.ilike('%' + term + '%') for column in columns]
    if term.isdigit():
        conditions.append(model.id == int(term))
    return or_(*conditions)


@admin_bp.route('/dashboard', methods=['GET'])
@role_required('admin')
def dashboard():
    return jsonify({
        'total_treks': Trek.query.count(),
        'total_users': User.query.filter_by(role='user').count(),
        'total_staff': User.query.filter_by(role='staff').count(),
        'total_bookings': Booking.query.count()
    })


@admin_bp.route('/reports', methods=['GET'])
@role_required('admin')
def reports():
    """Trekking statistics for the admin reports page."""
    treks_by_status = dict(db.session.query(Trek.status, func.count(Trek.id))
                           .group_by(Trek.status).all())
    treks_by_difficulty = dict(db.session.query(Trek.difficulty, func.count(Trek.id))
                               .group_by(Trek.difficulty).all())
    bookings_by_status = dict(db.session.query(Booking.status, func.count(Booking.id))
                              .group_by(Booking.status).all())
    popular = (db.session.query(Trek.name, Trek.location, func.count(Booking.id).label('bookings'))
               .join(Booking, Booking.trek_id == Trek.id)
               .filter(Booking.status.in_(['Booked', 'Completed']))
               .group_by(Trek.id)
               .order_by(func.count(Booking.id).desc())
               .limit(5).all())
    unique_trekkers = (db.session.query(func.count(func.distinct(Booking.user_id)))
                       .filter(Booking.status.in_(['Booked', 'Completed'])).scalar())

    return jsonify({
        'completed_treks': treks_by_status.get('Completed', 0),
        'unique_trekkers': unique_trekkers,
        'treks_by_status': treks_by_status,
        'treks_by_difficulty': treks_by_difficulty,
        'bookings_by_status': bookings_by_status,
        'popular_treks': [{'name': n, 'location': l, 'bookings': c} for n, l, c in popular]
    })


# ---------- Treks ----------

@admin_bp.route('/treks', methods=['GET'])
@role_required('admin')
def list_treks():
    search = request.args.get('q', '')
    treks = Trek.query.filter(search_filter(Trek, [Trek.name, Trek.location], search)).all()
    return jsonify([t.to_dict() for t in treks])


@admin_bp.route('/treks', methods=['POST'])
@role_required('admin')
def create_trek():
    data = request.get_json() or {}
    error = validate_trek(data)
    if error:
        return jsonify({'error': error}), 400

    trek = Trek(name=data['name'].strip(), location=data['location'].strip(),
                difficulty=data['difficulty'], duration=int(data['duration']),
                slots=int(data['slots']), start_date=date.fromisoformat(data['start_date']))
    db.session.add(trek)
    db.session.commit()
    clear_trek_cache()
    return jsonify({'message': 'Trek created'}), 201


@admin_bp.route('/treks/<int:trek_id>', methods=['PUT'])
@role_required('admin')
def update_trek(trek_id):
    trek = db.get_or_404(Trek, trek_id)
    data = request.get_json() or {}
    error = validate_trek(data)
    if error:
        return jsonify({'error': error}), 400

    trek.name = data['name'].strip()
    trek.location = data['location'].strip()
    trek.difficulty = data['difficulty']
    trek.duration = int(data['duration'])
    trek.slots = int(data['slots'])
    trek.start_date = date.fromisoformat(data['start_date'])
    db.session.commit()
    clear_trek_cache()
    return jsonify({'message': 'Trek updated'})


@admin_bp.route('/treks/<int:trek_id>', methods=['DELETE'])
@role_required('admin')
def delete_trek(trek_id):
    trek = db.get_or_404(Trek, trek_id)
    # Keep the booking history of users: a trek with bookings cannot be removed
    if trek.bookings:
        return jsonify({'error': 'This trek has booking history, so it cannot be removed'}), 400

    db.session.delete(trek)
    db.session.commit()
    clear_trek_cache()
    return jsonify({'message': 'Trek removed'})


@admin_bp.route('/treks/<int:trek_id>/assign', methods=['PUT'])
@role_required('admin')
def assign_staff(trek_id):
    """Assign an active staff member to a trek. A pending trek becomes approved."""
    trek = db.get_or_404(Trek, trek_id)
    staff = db.get_or_404(User, request.get_json()['staff_id'])
    if staff.role != 'staff':
        return jsonify({'error': 'Selected person is not a trek staff'}), 400
    if staff.status == 'blacklisted':
        return jsonify({'error': 'Blacklisted staff cannot be assigned to a trek'}), 400

    trek.staff_id = staff.id
    if trek.status == 'Pending':
        trek.status = 'Approved'
    db.session.commit()
    clear_trek_cache()
    return jsonify({'message': 'Staff assigned to trek'})


# ---------- Staff ----------

@admin_bp.route('/staff', methods=['GET'])
@role_required('admin')
def list_staff():
    search = request.args.get('q', '')
    staff = User.query.filter_by(role='staff').filter(
        search_filter(User, [User.name, User.email], search)).all()
    return jsonify([s.to_dict() for s in staff])


@admin_bp.route('/staff', methods=['POST'])
@role_required('admin')
def create_staff():
    data = request.get_json() or {}
    if not data.get('name') or not data.get('email') or not data.get('password'):
        return jsonify({'error': 'Name, email and password are required'}), 400
    if User.query.filter_by(email=data['email']).first():
        return jsonify({'error': 'Email is already registered'}), 400

    staff = User(name=data['name'], email=data['email'], contact=data.get('contact'),
                 password_hash=generate_password_hash(data['password']), role='staff')
    db.session.add(staff)
    db.session.flush()  # the user id is needed for the profile
    db.session.add(StaffProfile(user_id=staff.id, joined_on=today_date.today()))
    db.session.commit()
    return jsonify({'message': 'Trek staff created'}), 201


# ---------- Users ----------

@admin_bp.route('/users', methods=['GET'])
@role_required('admin')
def list_users():
    search = request.args.get('q', '')
    users = User.query.filter_by(role='user').filter(
        search_filter(User, [User.name, User.email], search)).all()
    return jsonify([u.to_dict() for u in users])


@admin_bp.route('/people/<int:user_id>/status', methods=['PUT'])
@role_required('admin')
def change_status(user_id):
    """Blacklist or whitelist a user or staff member."""
    person = db.get_or_404(User, user_id)
    if person.role == 'admin':
        return jsonify({'error': 'Admin cannot be blacklisted'}), 400

    person.status = 'active' if person.status == 'blacklisted' else 'blacklisted'
    db.session.commit()
    return jsonify({'message': 'Status changed to ' + person.status})


# ---------- Bookings ----------

@admin_bp.route('/bookings', methods=['GET'])
@role_required('admin')
def all_bookings():
    bookings = Booking.query.order_by(Booking.id.desc()).all()
    return jsonify([b.to_dict() for b in bookings])
