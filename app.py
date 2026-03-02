from flask import Flask
from models import db

def create_app():
    app = Flask(__name__)
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///makeup.db"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    app.secret_key = "secret"

    db.init_app(app)

    from routes.faculty_routes import faculty_bp
    from routes.student_routes import student_bp

    app.register_blueprint(faculty_bp)
    app.register_blueprint(student_bp)

    with app.app_context():
        db.create_all()

    return app


app = create_app()

if __name__ == "__main__":
    app.run(debug=True)