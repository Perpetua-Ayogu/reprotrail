
from flask import Blueprint, request, jsonify, session
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError

from app.extensions import db
from app.models.user import User


auth_bp = Blueprint("auth", __name__, url_prefix="/api")


# SIGNUP
@auth_bp.route("/signup", methods=["POST"])
def signup():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Invalid request data"}), 400

    username = data.get("username")
    email = data.get("email")
    password = data.get("password")

    if not all(
        isinstance(value, str)
        for value in [username, email, password]
    ):
        return jsonify({"error": "All fields are required"}), 400

    username = username.strip()
    email = email.strip().lower()

    if not username or not email or not password:
        return jsonify({"error": "All fields are required"}), 400

    if "@" not in email:
        return jsonify({"error": "Invalid email address"}), 400

    if len(password) < 8:
        return jsonify({
            "error": "Password must be at least 8 characters"
        }), 400

    existing_email = db.session.execute(
        select(User).where(User.email == email)
    ).scalar_one_or_none()

    if existing_email:
        return jsonify({"error": "Email already registered"}), 409

    existing_username = db.session.execute(
        select(User).where(User.username == username)
    ).scalar_one_or_none()

    if existing_username:
        return jsonify({"error": "Username already taken"}), 409

    user = User(username=username, email=email)
    user.set_password(password)

    db.session.add(user)

    try:
        db.session.commit()
    except IntegrityError:
        db.session.rollback()
        return jsonify({
            "error": "Username or email already exists"
        }), 409

    # Automatically log the new user in
    session.clear()
    session["user_id"] = user.id

    return jsonify({
        "message": "Account created successfully",
        "user": user.to_dict()
    }), 201


# LOGIN
@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Invalid request data"}), 400

    email = data.get("email")
    password = data.get("password")

    if not isinstance(email, str) or not isinstance(password, str):
        return jsonify({
            "error": "Email and password are required"
        }), 400

    email = email.strip().lower()

    if not email or not password:
        return jsonify({
            "error": "Email and password are required"
        }), 400

    # Find user in PostgreSQL
    user = db.session.execute(
        select(User).where(User.email == email)
    ).scalar_one_or_none()

    # Verify the entered password against the stored hash
    if user is None or not user.check_password(password):
        return jsonify({
            "error": "Invalid email or password"
        }), 401

    # Create Flask session after successful login
    session.clear()
    session["user_id"] = user.id

    return jsonify({
        "message": "Login successful",
        "user": user.to_dict()
    }), 200


# LOGOUT
@auth_bp.route("/logout", methods=["POST"])
def logout():
    session.clear()

    return jsonify({
        "message": "Logged out successfully"
    }), 200


# CHECK CURRENT USER
@auth_bp.route("/me", methods=["GET"])
def current_user():
    user_id = session.get("user_id")

    if user_id is None:
        return jsonify({
            "error": "Not logged in"
        }), 401

    user = db.session.get(User, user_id)

    if user is None:
        session.clear()
        return jsonify({
            "error": "User not found"
        }), 401

    return jsonify({
        "user": user.to_dict()
    }), 200


# PROTECTED ROUTE
@auth_bp.route("/protected", methods=["GET"])
def protected():
    user_id = session.get("user_id")

    if user_id is None:
        return jsonify({
            "error": "Unauthorized"
        }), 401

    user = db.session.get(User, user_id)

    if user is None:
        session.clear()
        return jsonify({
            "error": "Unauthorized"
        }), 401

    return jsonify({
        "message": "Access granted",
        "user": user.to_dict()
    }), 200
