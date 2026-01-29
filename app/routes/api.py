from flask import Blueprint, jsonify, current_app
from app.models.event_model import get_event_collection

# API endpoints for frontend
api_bp = Blueprint("api", __name__, url_prefix="/api")


@api_bp.route("/events", methods=["GET"])
def get_events():
    # Return latest stored events
    collection = get_event_collection(current_app)

    events = list(
        collection.find({}, {"_id": 0})
        .sort("timestamp", -1)
        .limit(20)
    )

    return jsonify(events)
