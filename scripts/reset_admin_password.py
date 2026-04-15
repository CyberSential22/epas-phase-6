import os
import sys
# Add parent directory to sys.path so we can import app
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app import create_app, db
from app.models.user import User

app = create_app()

with app.app_context():
    # Attempt to find the admin user by username or role
    admin = User.query.filter_by(username='Kashif Shaikh').first()
    
    if not admin:
        # Check by email if username doesn't match
        admin = User.query.filter_by(email='kashfshaikh2002@gmail.com').first()
    
    if admin:
        admin.set_password('password123')
        db.session.commit()
        print(f"Password for {admin.username} ({admin.email}) has been reset to: password123")
    else:
        print("Admin user not found. Please verify the username or email.")
