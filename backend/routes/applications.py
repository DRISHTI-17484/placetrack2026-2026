from flask import Blueprint, request, jsonify
from extensions import db
from models import Application
from flask_jwt_extended import jwt_required, get_jwt_identity

app_bp = Blueprint('applications', __name__)

@app_bp.route('/', methods=['GET'])
@jwt_required()
def get_apps():
    user_id = get_jwt_identity()

    apps = Application.query.filter_by(user_id=user_id).all()

    return jsonify([
        vars(a) for a in apps
    ])

@app_bp.route('/', methods=['POST'])
@jwt_required()
def add_app():
    data = request.json
    user_id = get_jwt_identity()

    app = Application(user_id=user_id, **data)

    db.session.add(app)
    db.session.commit()

    return jsonify({"msg": "Added"})