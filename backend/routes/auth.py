from flask import Blueprint, request, jsonify
from extensions import db
from models import User
from flask_jwt_extended import create_access_token
import bcrypt

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/register', methods=['POST'])
def register():
    data = request.json

    hashed = bcrypt.hashpw(data['password'].encode(), bcrypt.gensalt())

    user = User(
        name=data['name'],
        email=data['email'],
        password=hashed
    )

    db.session.add(user)
    db.session.commit()

    return jsonify({"msg": "Registered"})

@auth_bp.route('/login', methods=['POST'])
def login():
    data = request.json

    user = User.query.filter_by(email=data['email']).first()

    if not user:
        return jsonify({"msg": "User not found"}), 404

    if bcrypt.checkpw(data['password'].encode(), user.password):
        token = create_access_token(identity=user.id)

        return jsonify({
            "token": token,
            "name": user.name
        })

    return jsonify({"msg": "Wrong password"}), 401