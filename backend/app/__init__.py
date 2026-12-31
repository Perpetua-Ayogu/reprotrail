import os
from pathlib import Path

from dotenv import load_dotenv
from flask import Flask, jsonify

from app.extensions import db


def create_app():
    env_path = Path(__file__).resolve().parent.parent / ".env"
    load_dotenv(env_path)

    app = Flask(__name__)

    secret_key = os.getenv("SECRET_KEY")
    database_url = os.getenv("DATABASE_URL")

    if not secret_key:
        raise RuntimeError("SECRET_KEY is missing from backend/.env")

    if not database_url:
        raise RuntimeError("DATABASE_URL is missing from backend/.env")

    app.config["SECRET_KEY"] = secret_key
    app.config["SQLALCHEMY_DATABASE_URI"] = database_url
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    app.config["SESSION_COOKIE_HTTPONLY"] = True
    app.config["SESSION_COOKIE_SAMESITE"] = "Lax"

    db.init_app(app)

    # Import models so SQLAlchemy knows their tables.
    from app.models.user import User
    from app.models.issue import Issue
    from app.models.troubleshooting_step import TroubleshootingStep

    # Register API routes.
    from app.routes.auth import auth_bp
    from app.routes.issues import issues_bp
    from app.routes.troubleshooting_steps import troubleshooting_steps_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(issues_bp)
    app.register_blueprint(troubleshooting_steps_bp)

    @app.route("/api/health", methods=["GET"])
    def health():
        return jsonify({
            "message": "ReproTrail backend is running"
        })

    return app