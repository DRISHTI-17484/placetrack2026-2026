from extensions import db

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    email = db.Column(db.String(100), unique=True)
    password = db.Column(db.LargeBinary)

class Application(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer)
    company = db.Column(db.String(100))
    role = db.Column(db.String(100))
    package = db.Column(db.String(50))
    status = db.Column(db.String(50))
    applied_date = db.Column(db.String(50))
    deadline = db.Column(db.String(50))

class Company(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    role = db.Column(db.String(100))
    package = db.Column(db.String(50))
    slots = db.Column(db.Integer)

class Alumni(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    company = db.Column(db.String(100))
    role = db.Column(db.String(100))
    batch = db.Column(db.String(50))

class Notification(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer)
    title = db.Column(db.String(200))
    message = db.Column(db.String(300))
    time = db.Column(db.String(50))