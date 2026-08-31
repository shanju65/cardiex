from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from database import get_db
from models import User, FamilyProfile
from auth import get_current_user
import schemas

router = APIRouter(prefix="/family", tags=["Family Profiles"])

@router.post("/add", response_model=schemas.FamilyProfileResponse)
def add_family_member(profile: schemas.FamilyProfileCreate, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    """
    Creates a new family profile linked to the primary user account.
    """
    new_profile = FamilyProfile(
        primary_user_id=current_user.id,
        name=profile.name,
        relationship=profile.relationship,
        age=profile.age,
        gender=profile.gender
    )
    db.add(new_profile)
    db.commit()
    db.refresh(new_profile)
    return new_profile

@router.get("/list", response_model=list[schemas.FamilyProfileResponse])
def get_family_profiles(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    """
    Returns all family profiles linked to the current user.
    """
    profiles = db.query(FamilyProfile).filter(FamilyProfile.primary_user_id == current_user.id).all()
    return profiles
