import os
import sys

from sqlalchemy.orm import Session
import database, models, auth

def seed_test_user():
    db = database.SessionLocal()
    try:
        email = "sample@cardiex.com"
        password = "password123"
        
        # Check if exists
        existing_user = db.query(models.User).filter(models.User.email == email).first()
        if existing_user:
            print(f"User {email} already exists!")
            return
            
        hashed_password = auth.get_password_hash(password)
        new_user = models.User(
            full_name="John Doe",
            email=email,
            hashed_password=hashed_password
        )
        db.add(new_user)
        db.commit()
        db.refresh(new_user)
        
        print(f"Success! Registered {email} / {password}")
        
        # Add basic health profile
        new_profile = models.HealthProfile(
            user_id=new_user.id,
            age=45,
            gender="Male",
            height=175.5,
            weight=80.0,
            bmi=25.9,
            systolic_bp=120,
            diastolic_bp=80,
            cholesterol=180,
            smoker=False,
            diabetes=False,
            family_history=True,
            physical_activity_level="medium",
            current_medications="None",
            resting_heart_rate=72
        )
        db.add(new_profile)
        db.commit()
        print("Health profile populated.")
    except Exception as e:
        print(f"Error: {e}")
    finally:
        db.close()

if __name__ == "__main__":
    seed_test_user()
