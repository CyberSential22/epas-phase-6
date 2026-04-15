import os
import sys
# Add parent directory to sys.path so we can import app
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app import create_app, db
from app.models.user import User
from werkzeug.security import check_password_hash

app = create_app()

with app.app_context():
    admin = User.query.filter_by(username='Kashif Shaikh').first()
    if admin:
        passwords = ['password', 'password123', 'admin', 'admin123', 'Kashif@123', 'Kashif123']
        for p in passwords:
            if check_password_hash(admin.password_hash, p):
                print(f"Match found: {p}")
                sys.exit(0)
        print("No match found for common passwords.")
    else:
        print("User Kashif Shaikh not found.")
