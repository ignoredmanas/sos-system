from flask import Blueprint, jsonify, render_template

from extensions import db
from models.sos_event import SOSEvent
from models.trip import Trip
from models.user import User
from services.trip_service import trip_path

share_bp = Blueprint("share", __name__)


def live_trip(token):
    return Trip.query.filter_by(share_token=token, ended_at=None).first()


@share_bp.route("/live/<token>")
def live_page(token):
    return render_template("live.html", token=token), 200 if live_trip(token) else 404


@share_bp.route("/api/share/<token>")
def live_data(token):
    trip = live_trip(token)
    if not trip:
        return jsonify({"error": "sharing has ended"}), 404
    user = db.session.get(User, trip.user_id)
    return jsonify({
        "name": user.name,
        "sos_active": SOSEvent.query.filter_by(user_id=user.id, status="active").first() is not None,
        "points": [
            {"lat": p.latitude, "lng": p.longitude, "time": p.created_at.isoformat() + "Z"}
            for p in trip_path(trip)
        ],
    }), 200
