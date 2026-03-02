from flask import Blueprint, render_template, request, redirect
from models import db
from models.makeup_class import MakeupClass
from models.attendance import RemedialAttendance
from datetime import datetime

student_bp = Blueprint("student", __name__, url_prefix="/student")

@student_bp.route("/")
def student_dashboard():
    now = datetime.utcnow()
    classes = MakeupClass.query.filter(
        MakeupClass.start_datetime <= now,
        MakeupClass.end_datetime >= now
    ).all()

    return render_template("student.html", classes=classes)

@student_bp.route("/attendance/mark", methods=["POST"])
def mark_attendance():
    code = request.form["code"]
    name = request.form["name"]

    cls = MakeupClass.query.filter_by(remedial_code=code).first()

    if not cls:
        return "Invalid code", 400

    already = RemedialAttendance.query.filter_by(
        class_id=cls.id,
        student_name=name
    ).first()

    if already:
        return redirect("/student")

    db.session.add(
        RemedialAttendance(class_id=cls.id, student_name=name)
    )
    db.session.commit()

    return redirect("/student")