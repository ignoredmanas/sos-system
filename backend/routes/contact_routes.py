
from flask import Blueprint, request, jsonify, g
from extensions import db
from models.contact import Contact
from utils.jwt_utils import token_required

contact_bp = Blueprint("contacts", __name__, url_prefix="/api/contacts")

MAX_CONTACTS = 5


# ADD EMERGENCY CONTACT
@contact_bp.route("", methods=["POST"])
@token_required
def add_contact():

    data = request.get_json(silent=True) or {}

    name = data.get("name")
    phone = data.get("phone")
    relation = data.get("relation")

    if not isinstance(name, str) or not isinstance(phone, str):
        return jsonify({
            "error": "Name and phone are required"
        }), 400

    name = name.strip()
    phone = phone.strip()
    relation = relation.strip() if isinstance(relation, str) else None

    if not name or not phone:
        return jsonify({
            "error": "Name and phone cannot be empty"
        }), 400

    if len(name) > 100 or len(phone) > 15:
        return jsonify({
            "error": "Name or phone number is too long"
        }), 400

    user_id = g.current_user.id

    if Contact.query.filter_by(user_id=user_id).count() >= MAX_CONTACTS:
        return jsonify({
            "error": f"Maximum {MAX_CONTACTS} contacts allowed"
        }), 400

    existing_contact = Contact.query.filter_by(
        user_id=user_id,
        phone=phone
    ).first()

    if existing_contact:
        return jsonify({
            "error": "Contact already added"
        }), 409

    contact = Contact(
        user_id=user_id,
        name=name,
        phone=phone,
        relation=relation,
        telegram_chat_id=str(data.get("telegram_chat_id") or "").strip()[:32] or None
    )

    db.session.add(contact)
    db.session.commit()

    return jsonify({
        "message": "Contact added successfully",
        "contact": contact.to_dict()
    }), 201


# GET ALL CONTACTS OF LOGGED-IN USER
@contact_bp.route("", methods=["GET"])
@token_required
def get_contacts():

    user_id = g.current_user.id

    contacts = Contact.query.filter_by(
        user_id=user_id
    ).all()

    return jsonify({
        "total": len(contacts),
        "contacts": [contact.to_dict() for contact in contacts]
    }), 200


# UPDATE EMERGENCY CONTACT
@contact_bp.route("/<int:contact_id>", methods=["PUT"])
@token_required
def update_contact(contact_id):

    contact = db.session.get(Contact, contact_id)

    if not contact or contact.user_id != g.current_user.id:
        return jsonify({
            "error": "Contact not found"
        }), 404

    data = request.get_json(silent=True) or {}

    if "name" in data:
        name = data["name"]

        if not isinstance(name, str) or not name.strip():
            return jsonify({
                "error": "Name cannot be empty"
            }), 400

        if len(name.strip()) > 100:
            return jsonify({
                "error": "Name is too long"
            }), 400

        contact.name = name.strip()

    if "phone" in data:
        phone = data["phone"]

        if not isinstance(phone, str) or not phone.strip():
            return jsonify({
                "error": "Phone cannot be empty"
            }), 400

        phone = phone.strip()

        if len(phone) > 15:
            return jsonify({
                "error": "Phone number is too long"
            }), 400

        duplicate = Contact.query.filter(
            Contact.user_id == g.current_user.id,
            Contact.phone == phone,
            Contact.id != contact.id
        ).first()

        if duplicate:
            return jsonify({
                "error": "Contact already added"
            }), 409

        contact.phone = phone

    if "relation" in data:
        relation = data["relation"]

        if relation is not None and not isinstance(relation, str):
            return jsonify({
                "error": "Invalid relation"
            }), 400

        contact.relation = relation.strip() if relation else None

    if "telegram_chat_id" in data:
        contact.telegram_chat_id = str(data["telegram_chat_id"] or "").strip()[:32] or None

    db.session.commit()

    return jsonify({
        "message": "Contact updated successfully",
        "contact": contact.to_dict()
    }), 200


# DELETE EMERGENCY CONTACT
@contact_bp.route("/<int:contact_id>", methods=["DELETE"])
@token_required
def delete_contact(contact_id):

    contact = db.session.get(Contact, contact_id)

    if not contact or contact.user_id != g.current_user.id:
        return jsonify({
            "error": "Contact not found"
        }), 404

    db.session.delete(contact)
    db.session.commit()

    return jsonify({
        "message": "Contact deleted successfully"
    }), 200
