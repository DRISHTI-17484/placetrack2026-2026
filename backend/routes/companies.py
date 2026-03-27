from flask import Blueprint, jsonify
from models import Company

company_bp = Blueprint('companies', __name__)

@company_bp.route('/', methods=['GET'])
def get_companies():
    companies = Company.query.all()

    return jsonify([vars(c) for c in companies])