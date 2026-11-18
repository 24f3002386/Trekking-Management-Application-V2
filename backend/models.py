from datetime import datetime, timedelta
from extensions import db


class User(db.Model):
    """One table for all roles: admin, staff and user (trekker)."""
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(200), nullable=False)
    contact = db.Column(db.String(20))
    role = db.Column(db.String(10), nullable=False)               # admin / staff / user
    status = db.Column(db.String(15), default='active')           # active / blacklisted

    def to_dict(self):
        return {'id': self.id, 'name': self.name, 'email': self.email,
                'contact': self.contact, 'role': self.role, 'status': self.status}


class Trek(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    location = db.Column(db.String(100), nullable=False)
    difficulty = db.Column(db.String(10), nullable=False)         # Easy / Moderate / Hard
    duration = db.Column(db.Integer, nullable=False)              # in days
    slots = db.Column(db.Integer, nullable=False)                 # available slots
    status = db.Column(db.String(10), default='Pending')          # Pending / Approved / Open / Closed / Started / Completed
    start_date = db.Column(db.Date, nullable=False)
    staff_id = db.Column(db.Integer, db.ForeignKey('user.id'))

    staff = db.relationship('User', backref='assigned_treks')
    bookings = db.relationship('Booking', backref='trek', cascade='all, delete-orphan')

    def to_dict(self):
        end_date = self.start_date + timedelta(days=self.duration - 1)
        participants = [b for b in self.bookings if b.status == 'Booked']
        return {'id': self.id, 'name': self.name, 'location': self.location,
                'difficulty': self.difficulty, 'duration': self.duration,
                'slots': self.slots, 'status': self.status,
                'start_date': str(self.start_date), 'end_date': str(end_date),
                'staff_id': self.staff_id,
                'staff_name': self.staff.name if self.staff else None,
                'participants': len(participants)}


class Booking(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    trek_id = db.Column(db.Integer, db.ForeignKey('trek.id'), nullable=False)
    booking_date = db.Column(db.DateTime, default=datetime.now)
    status = db.Column(db.String(10), default='Booked')           # Booked / Cancelled / Completed
    payment_status = db.Column(db.String(10), default='Unpaid')   # Unpaid / Paid

    user = db.relationship('User', backref='bookings')

    def to_dict(self):
        end_date = self.trek.start_date + timedelta(days=self.trek.duration - 1)
        return {'id': self.id, 'status': self.status,
                'booking_date': self.booking_date.strftime('%Y-%m-%d'),
                'user_id': self.user_id, 'user_name': self.user.name,
                'user_email': self.user.email,
                'payment_status': self.payment_status,
                'trek_id': self.trek_id, 'trek_name': self.trek.name,
                'location': self.trek.location, 'trek_status': self.trek.status,
                'start_date': str(self.trek.start_date), 'end_date': str(end_date)}


class StaffProfile(db.Model):
    """Details of a trek staff member, created by the admin together with the user account."""
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), unique=True, nullable=False)
    joined_on = db.Column(db.Date, nullable=False)

    user = db.relationship('User', backref=db.backref('staff_profile', uselist=False))

    def to_dict(self):
        return {'id': self.id, 'user_id': self.user_id, 'name': self.user.name,
                'contact': self.user.contact, 'status': self.user.status,
                'joined_on': str(self.joined_on),
                'assigned_treks': [t.name for t in self.user.assigned_treks]}