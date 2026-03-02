from flask import Blueprint, request, jsonify
from datetime import datetime, timedelta
import random, string

from extensions import db
from models.makeup_class import MakeupClass

scheduler_bp = Blueprint("scheduler", __name__, url_prefix="/makeup")


def generate_code():
    return "".join(random.choices(string.ascii_uppercase + string.digits, k=6))


@scheduler_bp.route("/create", methods=["POST"])
def create_makeup_class():
    data = request.get_json()

    code = generate_code()

    start_dt = datetime.strptime(
        data["date"] + " " + data["time"], "%Y-%m-%d %H:%M"
    )
    end_dt = start_dt + timedelta(hours=1)

    cls = MakeupClass(
        title=data["title"],
        course_code=data["course"],
        description=data["desc"],
        start_datetime=start_dt,
        end_datetime=end_dt,
        room=data["room"],
        max_students=int(data["max"]),
        remedial_code=code,
        code_expiry=start_dt + timedelta(hours=2),
    )

    db.session.add(cls)
    db.session.commit()

    return jsonify({
        "code": code,
        "ends_at": cls.code_expiry.strftime("%H:%M")
    })