from flask import Blueprint, json, request, jsonify, current_app
from app.services.github_parser import parse_push, parse_pull_request
from app.models.event_model import get_event_collection

# GitHub webhook receiver blueprint
webhook = Blueprint('Webhook', __name__, url_prefix='/webhook')


@webhook.route('/github', methods=["POST"])
def github_webhook():
    # Handle GitHub webhook events
    event_type = request.headers.get("X-GitHub-Event")
    payload = request.json

    # Reject missing payloads
    if not payload:
        return jsonify({"error": "No payload"}), 400

    data = None

    try:
        # Parse push events
        if event_type == "push":
            data = parse_push(payload)

        # Parse pull request events
        elif event_type == "pull_request":
            data = parse_pull_request(payload)

        else:
            # Ignore other events
            return jsonify({"msg": "Event ignored"}), 200

        # Store event in database
        collection = get_event_collection(current_app)
        collection.insert_one(data)

        return jsonify({"msg": "Event stored"}), 201

    except Exception as e:
        print("Webhook error:", str(e))
        return jsonify({"error": "Webhook processing failed"}), 500
