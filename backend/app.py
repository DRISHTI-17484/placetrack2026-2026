from flask import Flask
from flask_cors import CORS
from extensions import db, jwt

from routes.auth import auth_bp
from routes.dashboard import dashboard_bp
from routes.applications import app_bp
from routes.companies import company_bp
from routes.alumni import alumni_bp
from routes.notifications import notif_bp

app = Flask(__name__)
CORS(app)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['JWT_SECRET_KEY'] = 'secret123'

db.init_app(app)
jwt.init_app(app)

# Register all routes
app.register_blueprint(auth_bp, url_prefix='/api/auth')
app.register_blueprint(dashboard_bp, url_prefix='/api/dashboard')
app.register_blueprint(app_bp, url_prefix='/api/applications')
app.register_blueprint(company_bp, url_prefix='/api/companies')
app.register_blueprint(alumni_bp, url_prefix='/api/alumni')
app.register_blueprint(notif_bp, url_prefix='/api/notifications')

with app.app_context():
    db.create_all()

if __name__ == "__main__":
    app.run(debug=True)