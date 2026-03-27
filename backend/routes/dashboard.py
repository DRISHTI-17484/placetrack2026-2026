from flask import Blueprint, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from models import Application

dashboard_bp = Blueprint('dashboard', __name__)

@dashboard_bp.route('/', methods=['GET'])
@jwt_required()
def dashboard():
    user_id = get_jwt_identity()

    apps = Application.query.filter_by(user_id=user_id).all()

    return jsonify({
        "applied": len(apps),
        "shortlisted": len([a for a in apps if a.status == "Shortlisted"]),
        "interviews": len([a for a in apps if a.status == "Interview"]),
        "offers": len([a for a in apps if a.status == "Offer"])
    })