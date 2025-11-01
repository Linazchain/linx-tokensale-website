# app.py - JWT API Version
from datetime import timedelta
from flask import Flask, jsonify
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
from flask_jwt_extended import JWTManager, create_access_token, jwt_required, get_jwt_identity

app = Flask(__name__)

# --- JWT CONFIGURATION ---
app.config['SECRET_KEY'] = 'your_strong_secret_key_here_change_in_production'
app.config["JWT_SECRET_KEY"] = "super_secret_jwt_key_for_linx_api_change_this"
app.config["JWT_ACCESS_TOKEN_EXPIRES"] = timedelta(hours=24)

# --- DATABASE CONFIGURATION ---
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///linazchain.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)
jwt = JWTManager(app)

# --- DATABASE MODELS ---
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(128), nullable=False)
    is_admin = db.Column(db.Boolean, default=False)
    kyc_status = db.Column(db.String(50), default='PENDING')
    two_factor_secret = db.Column(db.String(32))
    
    def set_password(self, password):
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

class Purchase(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    amount_matic = db.Column(db.Float, nullable=False)
    tx_hash = db.Column(db.String(200), unique=True, nullable=False)
    status = db.Column(db.String(50), default='PENDING_REVIEW')
    token_allocated = db.Column(db.Float, default=0)
    purchase_date = db.Column(db.DateTime, default=db.func.current_timestamp())
    
    user = db.relationship('User', backref='purchases')

# Import routes after models are defined
from routes import *

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(host='0.0.0.0', port=5000, debug=True)
