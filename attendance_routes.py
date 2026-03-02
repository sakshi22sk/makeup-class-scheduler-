from flask import Blueprint, request, jsonify
from extensions import db
from models.makeup_class import MakeupClass
from models.attendance import RemedialAttendance

attendance_bp = Blueprint("attendance", __name__)

@attendance_bp.route("/attendance/mark", methods=["POST"])
def mark_attendance():
    data = request.json
    code = data.get("code")
    student_name = data.get("student_name")

    makeup_class = MakeupClass.query.filter_by(remedial_code=code).first()

    if not makeup_class:
        return jsonify({"error": "Invalid code"}), 400

    already = RemedialAttendance.query.filter_by(
        makeup_class_id=makeup_class.id,
        student_name=student_name
    ).first()

    if already:
        return jsonify({"message": "Already marked"}), 200

    attendance = RemedialAttendance(
        makeup_class_id=makeup_class.id,
        student_name=student_name
    )

    db.session.add(attendance)
    db.session.commit()

    return jsonify({"message": "Attendance marked"})