from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

import models, schemas, auth, database

router = APIRouter(
    prefix="/family",
    tags=["Family Members (Phase 4)"],
)

@router.post("/", response_model=schemas.FamilyMemberResponse)
def add_family_member(
    member: schemas.FamilyMemberCreate,
    current_user: models.User = Depends(auth.get_current_user),
    db: Session = Depends(database.get_db)
):
    db_member = models.FamilyMember(**member.model_dump(), owner_user_id=current_user.id)
    db.add(db_member)
    db.commit()
    db.refresh(db_member)
    return db_member

@router.get("/", response_model=List[schemas.FamilyMemberResponse])
def get_family_members(
    current_user: models.User = Depends(auth.get_current_user),
    db: Session = Depends(database.get_db)
):
    return db.query(models.FamilyMember).filter(models.FamilyMember.owner_user_id == current_user.id).all()
