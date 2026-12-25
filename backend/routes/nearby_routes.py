from datetime import datetime, timedelta

from flask import Blueprint, request, jsonify, g

from extensions import db
from models.location import Location
from models.sos_event import SOSEvent
from models.sos_response import SOSResponse
from models.user import User
from utils.geo import distance_km
from utils.jwt_utils import token_required

nearby_bp = Blueprint("nearby", __name__, url_prefix="/api/nearby")

RADIUS_KM = 2
FRESH = timedelta(minutes=30)


@nearby_bp.route("/volunteer", methods=["PUT"])
@token_required
def set_volunteer():
    enabled = (request.get_json(silent=True) or {}).get("enabled")
    if not isinstance(enabled, bool):
        return jsonify({"error": "enabled must be true or false"}), 400
    g.current_user.is_volunteer = enabled
    db.session.commit()
    return jsonify({"user": g.current_user.to_dict()}), 200


@nearby_bp.route("/alerts", methods=["GET"])
@token_required
def nearby_alerts():
    if not (g.current_user.is_volunteer and g.current_user.volunteer_approved):
        return jsonify({"error": "approved volunteer mode is required"}), 403

    since = datetime.utcnow() - FRESH
    mine = (
        Location.query.filter(Location.user_id == g.current_user.id, Location.created_at >= since)
        .order_by(Location.id.desc())
        .first()
    )
    if not mine:
        return jsonify({"error": "turn on live location first"}), 400

    events = SOSEvent.query.filter(
        SOSEvent.status == "active",
        SOSEvent.user_id != g.current_user.id,
        SOSEvent.created_at >= since,
        SOSEvent.latitude.isnot(None),
    ).all()

    alerts = []
    for event in events:
        km = distance_km(mine.latitude, mine.longitude, event.latitude, event.longitude)
        if km <= RADIUS_KM:
            alerts.append({
                "id": event.id,
                "latitude": event.latitude,
                "longitude": event.longitude,
                "distance_km": round(km, 2),
                "created_at": event.created_at.isoformat(),
            })

    alerts.sort(key=lambda a: a["distance_km"])
    return jsonify({"alerts": alerts}), 200


@nearby_bp.route("/alerts/<int:event_id>/respond", methods=["POST"])
@token_required
def respond(event_id):
    # Only alerts this volunteer can currently see may be accepted
    result, status = nearby_alerts.__wrapped__()
    if status != 200:
        return result, status
    if event_id not in [a["id"] for a in result.get_json()["alerts"]]:
        return jsonify({"error": "alert not found"}), 404

    if not SOSResponse.query.filter_by(event_id=event_id, user_id=g.current_user.id).first():
        db.session.add(SOSResponse(event_id=event_id, user_id=g.current_user.id))
        db.session.commit()
    return jsonify({"message": "response recorded"}), 200


@nearby_bp.route("/alerts/<int:event_id>/responders", methods=["GET"])
@token_required
def responders(event_id):
    event = db.session.get(SOSEvent, event_id)
    if not event or event.user_id != g.current_user.id:
        return jsonify({"error": "alert not found"}), 404

    users = (
        db.session.query(User)
        .join(SOSResponse, SOSResponse.user_id == User.id)
        .filter(SOSResponse.event_id == event_id)
        .all()
    )
    return jsonify({"responders": [{"name": u.name, "phone": u.phone} for u in users]}), 200
