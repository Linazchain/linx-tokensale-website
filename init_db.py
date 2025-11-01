# init_db.py - Database initialization
from app import app, db, User
from werkzeug.security import generate_password_hash
import pyotp

with app.app_context():
    # Drop all tables and recreate
    db.drop_all()
    db.create_all()
    
    # Create admin user with 2FA
    admin_secret = pyotp.random_base32()
    admin = User(
        username='admin',
        email='admin@linazchain.com',
        is_admin=True,
        kyc_status='APPROVED',
        two_factor_secret=admin_secret
    )
    admin.set_password('admin123')  # Change this in production!
    
    # Create test user
    test_user = User(
        username='testuser',
        email='test@linazchain.com',
        kyc_status='APPROVED'
    )
    test_user.set_password('test123')
    
    db.session.add(admin)
    db.session.add(test_user)
    db.session.commit()
    
    print("✅ Database initialized successfully!")
    print(f"Admin 2FA Secret: {admin_secret}")
    print("Admin username: admin, password: admin123")
    print("Test user: testuser, password: test123")
