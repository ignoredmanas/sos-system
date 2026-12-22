import secrets
from datetime import datetime

from flask import current_app

from extensions import db
from models.location import Location
from models.trip import Trip
from utils.geo import distance_km

MAX_ACCURACY_M = 100
MAX_POINTS = 2000


def active_trip(user_id):
    return Trip.query.filter_by(user_id=user_id, ended_at=None).first()


def start_trip(user_id, by_sos=False):
    trip = active_trip(user_id)
    if trip:
        return trip
    trip = Trip(user_id=user_id, share_token=secrets.token_urlsafe(24), started_by_sos=by_sos)
    db.session.add(trip)
    db.session.commit()
    return trip


def end_trip(trip):
    trip.ended_at = datetime.utcnow()
    db.session.commit()


def share_url(trip):
    return f"{current_app.config['PUBLIC_URL']}/live/{trip.share_token}"


def trip_path(trip):
    query = Location.query.filter(
        Location.user_id == trip.user_id, Location.created_at >= trip.started_at
    )
    if trip.ended_at:
        query = query.filter(Location.created_at <= trip.ended_at)
    rows = query.order_by(Location.id.desc()).limit(MAX_POINTS).all()[::-1]
    return [p for p in rows if p.accuracy is None or p.accuracy <= MAX_ACCURACY_M]


def path_length_km(points):
    return round(sum(
        distance_km(a.latitude, a.longitude, b.latitude, b.longitude)
        for a, b in zip(points, points[1:])
    ), 3)


def trip_dict(trip):
    return {
        "id": trip.id,
        "started_at": trip.started_at.isoformat() + "Z",
        "ended_at": trip.ended_at.isoformat() + "Z" if trip.ended_at else None,
        "share_url": None if trip.ended_at else share_url(trip),
    }
