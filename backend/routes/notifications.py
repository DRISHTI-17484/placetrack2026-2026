from flask import Blueprint, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from models import Notification

notif_bp = Blueprint('notifications', __name__)

@notif_bp.route('/', methods=['GET'])
@jwt_required()
def get_notifications():
    user_id = get_jwt_identity()

    notes = Notification.query.filter_by(user_id=user_id).all()

    return jsonify([vars(n) for n in notes])