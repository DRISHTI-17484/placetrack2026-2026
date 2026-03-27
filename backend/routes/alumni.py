from flask import Blueprint, jsonify
from models import Alumni

alumni_bp = Blueprint('alumni', __name__)

@alumni_bp.route('/', methods=['GET'])
def get_alumni():
    alumni = Alumni.query.all()

    return jsonify([vars(a) for a in alumni])