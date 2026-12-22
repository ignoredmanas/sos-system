from datetime import datetime
from flask import Blueprint, request, jsonify, g
from utils.jwt_utils import token_required
from services.trip_service import start_trip, active_trip, end_trip, share_url
from extensions import db
from models.contact import Contact
from models.location import Location
from models.sos_event import SOSEvent
from services.notification_service import notify_contacts

sos_bp = Blueprint("sos", __name__, url_prefix="/api/sos")


def build_message(user, latitude, longitude):
    if latitude is not None and longitude is not None:
        maps_link = f"https://www.google.com/maps?q={latitude},{longitude}"
        return f"SOS! {user.name} needs help. Live location: {maps_link}"
    return f"SOS! {user.name} needs help. Location unavailable."


@sos_bp.route("/trigger", methods=["POST"])
@token_required
def trigger_sos():
    data = request.get_json() or {}

    user = g.current_user
    user_id = user.id
    latitude = data.get("latitude")
    longitude = data.get("longitude")

    active_event = SOSEvent.query.filter_by(user_id=user_id, status="active").first()
    if active_event:
        return jsonify({
            "message": "an SOS is already active",
            "sos_event": active_event.to_dict(),
            "notifications": notify_contacts(
                Contact.query.filter_by(user_id=user_id).all(), active_event.message
            ),
        }), 200

    if latitude is None or longitude is None:
        last_location = (
            Location.query.filter_by(user_id=user_id)
            .order_by(Location.created_at.desc(), Location.id.desc())
            .first()
        )
        if last_location:
            latitude = last_location.latitude
            longitude = last_location.longitude
    else:
        try:
            latitude = float(latitude)
            longitude = float(longitude)
        except (TypeError, ValueError):
            return jsonify({"error": "latitude and longitude must be numbers"}), 400
        if not (-90 <= latitude <= 90) or not (-180 <= longitude <= 180):
            return jsonify({"error": "invalid coordinates"}), 400

    live_link = share_url(start_trip(user_id, by_sos=True))
    message = build_message(user, latitude, longitude) + f" Track: {live_link}"
    if latitude is not None and longitude is not None:
        db.session.add(Location(user_id=user_id, latitude=latitude, longitude=longitude))

    event = SOSEvent(
        user_id=user_id,
        latitude=latitude,
        longitude=longitude,
        message=message,
        status="active",
    )
    db.session.add(event)
    db.session.commit()

    contacts = Contact.query.filter_by(user_id=user_id).all()

    return jsonify({
        "message": "SOS triggered",
        "sos_event": event.to_dict(),
        "notifications": notify_contacts(contacts, message),
    }), 201


@sos_bp.route("/<int:event_id>/resolve", methods=["POST"])
@token_required
def resolve_sos(event_id):
    event = SOSEvent.query.get(event_id)
    if not event or event.user_id != g.current_user.id:
        return jsonify({"error": "SOS event not found"}), 404

    if event.status != "active":
        return jsonify({"error": "SOS event is already closed"}), 400

    event.status = "resolved"
    event.resolved_at = datetime.utcnow()
    db.session.commit()

    trip = active_trip(event.user_id)
    if trip and trip.started_by_sos:
        end_trip(trip)

    return jsonify({"message": "SOS resolved", "sos_event": event.to_dict()}), 200


@sos_bp.route("/<int:user_id>/history", methods=["GET"])
@token_required
def sos_history(user_id):
    if user_id != g.current_user.id:
        return jsonify({"error": "not allowed"}), 403

    events = (
        SOSEvent.query.filter_by(user_id=user_id)
        .order_by(SOSEvent.created_at.desc(), SOSEvent.id.desc())
        .all()
    )

    return jsonify({"sos_events": [e.to_dict() for e in events]}), 200