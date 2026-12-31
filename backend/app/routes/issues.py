from flask import Blueprint, request, jsonify, session
from sqlalchemy import select

from app.extensions import db
from app.models.issue import Issue


issues_bp = Blueprint(
    "issues",
    __name__,
    url_prefix="/api"
)

VALID_STATUSES = {"Open", "In Progress", "Resolved"}

TEXT_FIELDS = (
    "title",
    "description",
    "project_name",
    "error_message",
    "code_snippet",
    "programming_language",
    "final_solution"
)


def validate_issue_data(data, creating=False):
    if not isinstance(data, dict):
        return "Request must contain a JSON object"

    if creating and "title" not in data:
        return "Title is required"

    if "title" in data:
        title = data["title"]
        if not isinstance(title, str) or not title.strip():
            return "Title is required"
        if len(title.strip()) > 200:
            return "Title is too long"

    for field in TEXT_FIELDS:
        if field == "title":
            continue

        value = data.get(field)

        if value is not None and not isinstance(value, str):
            return f"{field} must be text"

    if "status" in data and data["status"] not in VALID_STATUSES:
        return "Invalid issue status"

    return None


def find_owned_issue(issue_id, user_id):
    issue = db.session.get(Issue, issue_id)

    if issue is None or issue.user_id != user_id:
        return None

    return issue


@issues_bp.route("/issues", methods=["POST"])
def create_issue():
    user_id = session.get("user_id")

    if user_id is None:
        return jsonify({"error": "Login required"}), 401

    data = request.get_json(silent=True)
    error = validate_issue_data(data, creating=True)

    if error:
        return jsonify({"error": error}), 400

    issue = Issue.from_dict(data, user_id)

    db.session.add(issue)
    db.session.commit()

    return jsonify(issue.to_dict()), 201


@issues_bp.route("/issues", methods=["GET"])
def get_issues():
    user_id = session.get("user_id")

    if user_id is None:
        return jsonify({"error": "Login required"}), 401

    issues = db.session.execute(
        select(Issue)
        .where(Issue.user_id == user_id)
        .order_by(Issue.created_at.desc())
    ).scalars().all()

    return jsonify([issue.to_dict() for issue in issues]), 200


@issues_bp.route("/issues/<int:issue_id>", methods=["GET"])
def get_issue(issue_id):
    user_id = session.get("user_id")

    if user_id is None:
        return jsonify({"error": "Login required"}), 401

    issue = find_owned_issue(issue_id, user_id)

    if issue is None:
        return jsonify({"error": "Issue not found"}), 404

    return jsonify(issue.to_dict()), 200


@issues_bp.route("/issues/<int:issue_id>", methods=["PUT"])
def update_issue(issue_id):
    user_id = session.get("user_id")

    if user_id is None:
        return jsonify({"error": "Login required"}), 401

    issue = find_owned_issue(issue_id, user_id)

    if issue is None:
        return jsonify({"error": "Issue not found"}), 404

    data = request.get_json(silent=True)
    error = validate_issue_data(data)

    if error:
        return jsonify({"error": error}), 400

    issue.update_from_dict(data)
    db.session.commit()

    return jsonify(issue.to_dict()), 200


@issues_bp.route("/issues/<int:issue_id>", methods=["DELETE"])
def delete_issue(issue_id):
    user_id = session.get("user_id")

    if user_id is None:
        return jsonify({"error": "Login required"}), 401

    issue = find_owned_issue(issue_id, user_id)

    if issue is None:
        return jsonify({"error": "Issue not found"}), 404

    db.session.delete(issue)
    db.session.commit()

    return jsonify({"message": "Issue deleted successfully"}), 200