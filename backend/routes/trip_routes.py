from flask import Blueprint, jsonify, g

from extensions import db
from models.trip import Trip
from services.trip_service import (
    start_trip, end_trip, trip_path, path_length_km, trip_dict,
)
from utils.jwt_utils import token_required

trip_bp = Blueprint("trips", __name__, url_prefix="/api/trips")


def own_trip(trip_id):
    trip = db.session.get(Trip, trip_id)
    return trip if trip and trip.user_id == g.current_user.id else None


@trip_bp.route("/start", methods=["POST"])
@token_required
def start():
    return jsonify({"trip": trip_dict(start_trip(g.current_user.id))}), 200


@trip_bp.route("/<int:trip_id>/end", methods=["POST"])
@token_required
def end(trip_id):
    trip = own_trip(trip_id)
    if not trip:
        return jsonify({"error": "trip not found"}), 404
    if not trip.ended_at:
        end_trip(trip)
    return jsonify({"trip": trip_dict(trip)}), 200


@trip_bp.route("", methods=["GET"])
@token_required
def list_trips():
    trips = Trip.query.filter_by(user_id=g.current_user.id).order_by(Trip.id.desc()).limit(50)
    return jsonify({"trips": [trip_dict(t) for t in trips]}), 200


@trip_bp.route("/<int:trip_id>/path", methods=["GET"])
@token_required
def path(trip_id):
    trip = own_trip(trip_id)
    if not trip:
        return jsonify({"error": "trip not found"}), 404
    points = trip_path(trip)
    return jsonify({
        "trip": trip_dict(trip),
        "distance_km": path_length_km(points),
        "points": [p.to_dict() for p in points],
    }), 200
