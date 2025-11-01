# routes.py - JWT API Routes
from flask import request, jsonify
from app import app, db, User, Purchase
from werkzeug.security import check_password_hash
import pyotp
from datetime import datetime
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity

# Import web3 and KYC services
try:
    from web3_service import is_transaction_confirmed, LINX_WALLET_ADDRESS
except ImportError:
    LINX_WALLET_ADDRESS = "0xYourWalletAddress"
    def is_transaction_confirmed(tx_hash, wallet, amount):
        return "PENDING: web3_service not configured"

try:
    from kyc_service import get_sumsub_access_token
except ImportError:
    def get_sumsub_access_token(user):
        return None

# Helper function to get current user
def get_current_user():
    user_id = get_jwt_identity()
    return User.query.get(user_id)

# ============================================
# AUTHENTICATION ROUTES
# ============================================

@app.route('/api/login', methods=['POST'])
def api_login():
    """API login endpoint - returns JWT token"""
    data = request.get_json()
    
    if not data:
        return jsonify({"msg": "Missing JSON in request"}), 400
    
    username = data.get('username')
    password = data.get('password')
    
    if not username or not password:
        return jsonify({"msg": "Missing username or password"}), 400
    
    user = User.query.filter_by(username=username).first()
    
    if not user or not user.check_password(password):
        return jsonify({"msg": "Bad username or password"}), 401
    
    # 2FA check for admin users
    if user.is_admin and user.two_factor_secret:
        two_factor_code = data.get('two_factor_code')
        
        if not two_factor_code:
            return jsonify({
                "msg": "2FA required for admin users",
                "requires_2fa": True
            }), 401
        
        if not pyotp.TOTP(user.two_factor_secret).verify(two_factor_code):
            return jsonify({"msg": "Invalid 2FA code"}), 401
    
    # Create JWT token
    access_token = create_access_token(identity=user.id)
    
    return jsonify({
        "access_token": access_token,
        "user_id": user.id,
        "username": user.username,
        "is_admin": user.is_admin,
        "kyc_status": user.kyc_status
    }), 200

@app.route('/api/logout', methods=['POST'])
@jwt_required()
def api_logout():
    """Logout endpoint - client should discard token"""
    return jsonify({"msg": "Successfully logged out"}), 200

@app.route('/api/register', methods=['POST'])
def api_register():
    """User registration endpoint"""
    data = request.get_json()
    
    if not data:
        return jsonify({"msg": "Missing JSON in request"}), 400
    
    username = data.get('username')
    email = data.get('email')
    password = data.get('password')
    
    if not username or not email or not password:
        return jsonify({"msg": "Missing required fields"}), 400
    
    # Check if user exists
    if User.query.filter_by(username=username).first():
        return jsonify({"msg": "Username already exists"}), 400
    
    if User.query.filter_by(email=email).first():
        return jsonify({"msg": "Email already exists"}), 400
    
    # Create new user
    new_user = User(username=username, email=email)
    new_user.set_password(password)
    
    db.session.add(new_user)
    db.session.commit()
    
    return jsonify({
        "msg": "User registered successfully",
        "user_id": new_user.id,
        "username": new_user.username
    }), 201

# ============================================
# PROTECTED USER ROUTES
# ============================================

@app.route('/api/profile', methods=['GET'])
@jwt_required()
def api_profile():
    """Get current user profile"""
    current_user = get_current_user()
    
    if not current_user:
        return jsonify({"msg": "User not found"}), 404
    
    return jsonify({
        "id": current_user.id,
        "username": current_user.username,
        "email": current_user.email,
        "is_admin": current_user.is_admin,
        "kyc_status": current_user.kyc_status
    }), 200

@app.route('/api/purchases', methods=['GET'])
@jwt_required()
def api_user_purchases():
    """Get current user's purchase history"""
    current_user = get_current_user()
    
    if not current_user:
        return jsonify({"msg": "User not found"}), 404
    
    purchases = Purchase.query.filter_by(user_id=current_user.id).all()
    
    purchase_data = []
    for p in purchases:
        purchase_data.append({
            'id': p.id,
            'amount_matic': p.amount_matic,
            'tx_hash': p.tx_hash,
            'status': p.status,
            'tokens_allocated': p.token_allocated,
            'purchase_date': p.purchase_date.isoformat()
        })
    
    return jsonify({
        "total_purchases": len(purchases),
        "purchases": purchase_data
    }), 200

# ============================================
# ADMIN ROUTES
# ============================================

@app.route('/api/admin/dashboard', methods=['GET'])
@jwt_required()
def api_admin_dashboard():
    """Admin dashboard - view all purchases"""
    current_user = get_current_user()
    
    if not current_user or not current_user.is_admin:
        return jsonify({"msg": "Access Denied: Admin role required"}), 403
    
    all_purchases = Purchase.query.all()
    
    purchase_data = []
    for p in all_purchases:
        purchase_data.append({
            'id': p.id,
            'username': p.user.username,
            'user_id': p.user_id,
            'amount_matic': p.amount_matic,
            'tx_hash': p.tx_hash,
            'status': p.status,
            'tokens_allocated': p.token_allocated,
            'purchase_date': p.purchase_date.isoformat()
        })
    
    return jsonify({
        "admin_id": current_user.id,
        "total_purchases": len(all_purchases),
        "purchases": purchase_data
    }), 200

# ============================================
# KYC ROUTES
# ============================================

@app.route('/api/kyc/start', methods=['GET'])
@jwt_required()
def api_start_kyc():
    """Start KYC verification process"""
    current_user = get_current_user()
    
    if not current_user:
        return jsonify({"msg": "User not found"}), 404
    
    if current_user.kyc_status == 'APPROVED':
        return jsonify({
            "msg": "KYC already approved",
            "kyc_status": "APPROVED"
        }), 200
    
    access_token = get_sumsub_access_token(current_user)
    
    if access_token:
        return jsonify({
            "msg": "KYC token generated",
            "access_token": access_token,
            "kyc_status": current_user.kyc_status
        }), 200
    else:
        return jsonify({"msg": "Failed to generate KYC session token"}), 500

@app.route('/api/kyc/status', methods=['GET'])
@jwt_required()
def api_kyc_status():
    """Check KYC status"""
    current_user = get_current_user()
    
    if not current_user:
        return jsonify({"msg": "User not found"}), 404
    
    return jsonify({
        "kyc_status": current_user.kyc_status
    }), 200

# ============================================
# PURCHASE ROUTES
# ============================================

@app.route('/api/buy', methods=['GET'])
@jwt_required()
def api_buy_tokens():
    """Get purchase information"""
    current_user = get_current_user()
    
    if not current_user:
        return jsonify({"msg": "User not found"}), 404
    
    if current_user.kyc_status != 'APPROVED':
        return jsonify({
            "msg": "KYC required",
            "status": "KYC_PENDING",
            "kyc_status": current_user.kyc_status
        }), 403
    
    return jsonify({
        "msg": "KYC Approved. Ready to purchase.",
        "kyc_status": "APPROVED",
        "linx_wallet_address": LINX_WALLET_ADDRESS,
        "token_rate": 100,
        "currency": "MATIC"
    }), 200

@app.route('/api/confirm_purchase', methods=['POST'])
@jwt_required()
def api_confirm_purchase():
    """Confirm and verify purchase transaction"""
    current_user = get_current_user()
    data = request.get_json()
    
    if not current_user:
        return jsonify({"msg": "User not found"}), 404
    
    if current_user.kyc_status != 'APPROVED':
        return jsonify({
            "msg": "KYC required",
            "status": "KYC_PENDING"
        }), 403
    
    if not data:
        return jsonify({"msg": "Missing JSON in request"}), 400
    
    tx_hash = data.get('tx_hash', '').strip()
    
    try:
        amount_matic = float(data.get('amount', 0))
        if amount_matic <= 0:
            raise ValueError("Invalid amount")
    except (TypeError, ValueError):
        return jsonify({"msg": "Invalid purchase amount or transaction hash"}), 400
    
    # Check for duplicate transaction
    existing_purchase = Purchase.query.filter_by(tx_hash=tx_hash).first()
    if existing_purchase:
        return jsonify({
            "msg": "Transaction already submitted",
            "status": existing_purchase.status,
            "purchase_id": existing_purchase.id
        }), 400
    
    # Create preliminary record
    new_purchase = Purchase(
        user_id=current_user.id,
        amount_matic=amount_matic,
        tx_hash=tx_hash,
        status='PENDING_REVIEW'
    )
    db.session.add(new_purchase)
    db.session.commit()
    
    # Verify transaction on blockchain
    try:
        verification_status = is_transaction_confirmed(tx_hash, LINX_WALLET_ADDRESS, amount_matic)
        
        if verification_status == 'CONFIRMED':
            TOKEN_EXCHANGE_RATE = 100
            tokens = amount_matic * TOKEN_EXCHANGE_RATE
            
            new_purchase.status = 'CONFIRMED'
            new_purchase.token_allocated = tokens
            db.session.commit()
            
            return jsonify({
                "msg": "Purchase confirmed!",
                "status": "CONFIRMED",
                "tokens_allocated": tokens,
                "purchase_id": new_purchase.id
            }), 200
        else:
            simple_status = verification_status.split(':')[0]
            new_purchase.status = simple_status
            db.session.commit()
            
            return jsonify({
                "msg": f"Verification status: {verification_status}",
                "status": simple_status,
                "purchase_id": new_purchase.id
            }), 202
    except Exception as e:
        new_purchase.status = 'ERROR'
        db.session.commit()
        
        return jsonify({
            "msg": f"Verification error: {str(e)}",
            "status": "ERROR",
            "purchase_id": new_purchase.id
        }), 500

@app.route('/api/purchase_status/<int:purchase_id>', methods=['GET'])
@jwt_required()
def api_purchase_status(purchase_id):
    """Get purchase status"""
    current_user = get_current_user()
    
    if not current_user:
        return jsonify({"msg": "User not found"}), 404
    
    purchase = Purchase.query.get(purchase_id)
    
    if not purchase:
        return jsonify({"msg": "Purchase not found"}), 404
    
    if purchase.user_id != current_user.id:
        return jsonify({"msg": "Unauthorized access"}), 403
    
    return jsonify({
        "id": purchase.id,
        "amount_matic": purchase.amount_matic,
        "tx_hash": purchase.tx_hash,
        "status": purchase.status,
        "tokens_allocated": purchase.token_allocated,
        "purchase_date": purchase.purchase_date.isoformat()
    }), 200

# ============================================
# HEALTH CHECK
# ============================================

@app.route('/api/health', methods=['GET'])
def api_health():
    """API health check"""
    return jsonify({
        "status": "healthy",
        "api_version": "1.0",
        "timestamp": datetime.utcnow().isoformat()
    }), 200
