from flask import Blueprint, request, jsonify, session
from sqlalchemy import select

from app.extensions import db
from app.models.issue import Issue
from app.models.troubleshooting_step import TroubleshootingStep


troubleshooting_steps_bp = Blueprint(
    "troubleshooting_steps",
    __name__,
    url_prefix="/api"
)


def find_owned_step(step_id, user_id):
    step = db.session.get(TroubleshootingStep, step_id)

    if step is None or step.issue.user_id != user_id:
        return None

    return step


@troubleshooting_steps_bp.route(
    "/troubleshooting_steps",
    methods=["POST"]
)
def create_troubleshooting_step():
    user_id = session.get("user_id")

    if user_id is None:
        return jsonify({"error": "Login required"}), 401

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Invalid JSON data"}), 400

    issue_id = data.get("issue_id")
    step_text = data.get("step")
    outcome = data.get("outcome")

    if type(issue_id) is not int:
        return jsonify({"error": "Valid issue_id is required"}), 400

    if not isinstance(step_text, str) or not step_text.strip():
        return jsonify({"error": "Step is required"}), 400

    if outcome is not None and not isinstance(outcome, str):
        return jsonify({"error": "Outcome must be text"}), 400

    issue = db.session.get(Issue, issue_id)

    if issue is None or issue.user_id != user_id:
        return jsonify({"error": "Issue not found"}), 404

    step = TroubleshootingStep.from_dict(data, issue_id)

    db.session.add(step)
    db.session.commit()

    return jsonify(step.to_dict()), 201


@troubleshooting_steps_bp.route(
    "/issues/<int:issue_id>/troubleshooting_steps",
    methods=["GET"]
)
def get_troubleshooting_steps(issue_id):
    user_id = session.get("user_id")

    if user_id is None:
        return jsonify({"error": "Login required"}), 401

    issue = db.session.get(Issue, issue_id)

    if issue is None or issue.user_id != user_id:
        return jsonify({"error": "Issue not found"}), 404

    steps = db.session.execute(
        select(TroubleshootingStep)
        .where(TroubleshootingStep.issue_id == issue_id)
        .order_by(TroubleshootingStep.created_at)
    ).scalars().all()

    return jsonify([step.to_dict() for step in steps]), 200


@troubleshooting_steps_bp.route(
    "/troubleshooting_steps/<int:step_id>",
    methods=["GET"]
)
def get_troubleshooting_step(step_id):
    user_id = session.get("user_id")

    if user_id is None:
        return jsonify({"error": "Login required"}), 401

    step = find_owned_step(step_id, user_id)

    if step is None:
        return jsonify({"error": "Step not found"}), 404

    return jsonify(step.to_dict()), 200


@troubleshooting_steps_bp.route(
    "/troubleshooting_steps/<int:step_id>",
    methods=["PUT"]
)
def update_troubleshooting_step(step_id):
    user_id = session.get("user_id")

    if user_id is None:
        return jsonify({"error": "Login required"}), 401

    step = find_owned_step(step_id, user_id)

    if step is None:
        return jsonify({"error": "Step not found"}), 404

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Invalid JSON data"}), 400

    if "issue_id" in data:
        return jsonify({
            "error": "Cannot change the issue assigned to a step"
        }), 400

    if "step" in data:
        value = data["step"]

        if not isinstance(value, str) or not value.strip():
            return jsonify({"error": "Step cannot be empty"}), 400

    if "outcome" in data:
        outcome = data["outcome"]

        if outcome is not None and not isinstance(outcome, str):
            return jsonify({"error": "Outcome must be text"}), 400

    step.update_from_dict(data)
    db.session.commit()

    return jsonify(step.to_dict()), 200


@troubleshooting_steps_bp.route(
    "/troubleshooting_steps/<int:step_id>",
    methods=["DELETE"]
)
def delete_troubleshooting_step(step_id):
    user_id = session.get("user_id")

    if user_id is None:
        return jsonify({"error": "Login required"}), 401

    step = find_owned_step(step_id, user_id)

    if step is None:
        return jsonify({"error": "Step not found"}), 404

    db.session.delete(step)
    db.session.commit()

    return jsonify({
        "message": "Troubleshooting step deleted successfully"
    }), 200