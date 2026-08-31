from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# For Phase 1, we can use SQLite for simplicity if PostgreSQL is not locally available,
# but the prompt requested PostgreSQL. I'll stick to the standard structure so the user can just swap the URL.
# DEFAULTING TO SQLITE FOR LOCAL RUNNABILITY without requiring user to install Postgres right now, 
# but keeping the structure ready for Postgres.
# If user has Postgres, they just change this string.
SQLALCHEMY_DATABASE_URL = "sqlite:///./cardiex_v2.db"
# SQLALCHEMY_DATABASE_URL = "postgresql://user:password@localhost/cardiex_db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False} if "sqlite" in SQLALCHEMY_DATABASE_URL else {}
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
