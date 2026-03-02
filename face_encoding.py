from . import db

class FaceEncoding(db.Model):
    __tablename__ = "face_encodings"

    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer)
    encoding = db.Column(db.LargeBinary)
