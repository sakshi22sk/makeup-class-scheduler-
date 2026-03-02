from flask import Blueprint, render_template, request, jsonify
from models import db
from models.makeup_class import MakeupClass
from models.attendance import RemedialAttendance
from datetime import datetime, timedelta
import uuid
from utils.code_generator import generate_code
faculty_bp = Blueprint("faculty", __name__)

@faculty_bp.route("/")
def dashboard():
    classes = MakeupClass.query.all()

    attendance_map = {
        c.id: RemedialAttendance.query.filter_by(class_id=c.id).count()
        for c in classes
    }

    return render_template(
        "faculty_dashboard.html",
        classes=classes,
        attendance_map=attendance_map
    )
from flask import request, jsonify

@faculty_bp.route("/makeup/create", methods=["POST"])
def create_makeup():
    data = request.get_json(silent=True)

    if not data:
        data = request.form  # fallback for form submit

    title = data.get("title")
    course = data.get("course")
    room = data.get("room")

    # generate code
    code = generate_code()

    return jsonify({
        "code": code
    })