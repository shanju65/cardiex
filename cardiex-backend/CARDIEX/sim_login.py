import auth
import database
import models

db = database.SessionLocal()
user = db.query(models.User).filter(models.User.email == "sample@cardiex.com").first()

if not user:
    print("User not found!")
else:
    print(f"Hashed password: {user.hashed_password}")
    try:
        res = auth.verify_password("password123", user.hashed_password)
        print(f"Verification matched: {res}")
    except Exception as e:
        print(f"Verification crashed! {type(e).__name__}: {str(e)}")
