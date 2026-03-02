from models import db
from datetime import datetime

class RemedialAttendance(db.Model):
    id = db.Column(db.Integer, primary_key=True)

    class_id = db.Column(db.Integer, db.ForeignKey("makeup_class.id"))
    student_name = db.Column(db.String(100))

    marked_at = db.Column(db.DateTime, default=datetime.utcnow)