#!/usr/bin/env python3
import os
import sys

# Add the project directory to Python path
sys.path.insert(0, '/home/jcooper2746/mysite')

from app import app, db, User, WorkerRole

def setup_database():
    with app.app_context():
        print("Creating database tables...")
        db.create_all()
        
        if not User.query.filter_by(username='admin').first():
            # Create admin user
            admin = User(username="admin", role="admin", full_name="System Administrator")
            admin.set_password("adminpassword")
            db.session.add(admin)
            
            # Create sample users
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
                user.set_password("SATTWO2025")
                db.session.add(user)
            
            # Create worker roles
            worker_roles = [
                ("Apprentice", 25.00),
                ("Journeyman", 45.00),
                ("JW", 64.94),
                ("Foreman", 55.00)
            ]
            
            for role_name, rate in worker_roles:
                role = WorkerRole(name=role_name, hourly_rate=rate, is_active=True)
                db.session.add(role)
            
            db.session.commit()
            print("✓ Database setup completed!")
            print("✓ Admin user: admin / adminpassword")
            print("✓ Other users password: SATTWO2025")
        else:
            print("Database already exists!")

if __name__ == "__main__":
    setup_database()