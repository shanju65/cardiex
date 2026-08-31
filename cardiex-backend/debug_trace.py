import database, models
from routers import auth_router
from schemas import UserCreate
import traceback

try:
    db = database.SessionLocal()
    req = UserCreate(name="DebugUser", email="debug12@example.com", password="password")
    res = auth_router.register(req, db)
    print("Success:", res)
except Exception as e:
    traceback.print_exc()
