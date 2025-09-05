# create_fresh_database.py
# Run this script to create a fresh database with the new schema

import os
from app import app, db, User, WorkOrder

def create_fresh_database():
    """Create a fresh database with new schema"""
    
    # Backup the old database (optional)
    if os.path.exists('workorders.db'):
        import shutil
        shutil.copy('workorders.db', 'workorders_backup.db')
        print("Backed up old database to workorders_backup.db")
        
        # Remove old database
        os.remove('workorders.db')
        print("Removed old database")
    
    # Remove migrations folder to start fresh
    if os.path.exists('migrations'):
        import shutil
        shutil.rmtree('migrations')
        print("Removed old migrations")
    
    with app.app_context():
        # Create all tables with new schema
        db.create_all()
        print("Created new database with updated schema")
        
        # Create default admin user
        admin = User(username="admin", role="admin")
        admin.set_password("adminpassword")
        
        # Create some sample users
        users_to_create = [
            ("CHinkle", "Curtis Hinkle"),
            ("RHinkle", "Ron Hinkle"), 
            ("ASeymour", "Andrew Seymour"),
            ("AAviles", "Alex Aviles"),
            ("AYork", "Austin York"),
            ("MWestmoreland", "Micky Westmoreland"),
            ("BNewton", "Beverly Newton"),
            ("BParis", "Benjamin Paris")
        ]
        
        for username, full_name in users_to_create:
            user = User(username=username, full_name=full_name, role="user")
            user.set_password("SATTWO2025")  # Changed default password
            db.session.add(user)
        
        db.session.add(admin)
        db.session.commit()
        
        print("Created default users")
        print("Admin username: admin, password: adminpassword")
        print("User password for all others: SATTWO2025")

if __name__ == '__main__':
    create_fresh_database()
    print("Fresh database created successfully!")
    print("You can now start your application.")