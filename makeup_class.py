from models import db
from datetime import datetime

class MakeupClass(db.Model):
    id = db.Column(db.Integer, primary_key=True)

    title = db.Column(db.String(200))
    course_code = db.Column(db.String(50))
    description = db.Column(db.Text)

    start_datetime = db.Column(db.DateTime, nullable=False)
    end_datetime = db.Column(db.DateTime, nullable=False)

    room = db.Column(db.String(50))
    max_students = db.Column(db.Integer)

    remedial_code = db.Column(db.String(10), unique=True)
    code_expiry = db.Column(db.DateTime)

    created_at = db.Column(db.DateTime, default=datetime.utcnow)