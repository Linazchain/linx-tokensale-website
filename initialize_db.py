from app import app, db
import routes # Registers all models and routes
with app.app_context():
    print("Creating database tables...")
    db.create_all()
    print("Database tables created successfully!")
