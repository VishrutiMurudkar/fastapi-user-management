from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from .database import SessionLocal
from . import models, schemas
from .auth import get_current_user_email

router = APIRouter(prefix="/applications", tags=["Applications"])

# Database dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Create application
@router.post("/", response_model=schemas.ApplicationResponse)
def create_application(
    application: schemas.ApplicationCreate,
    email: str = Depends(get_current_user_email),
    db: Session = Depends(get_db)
):
    user = db.query(models.User).filter(models.User.email == email).first()

    new_application = models.Application(
        title=application.title,
        description=application.description,
        owner_id=user.id
    )

    db.add(new_application)
    db.commit()
    db.refresh(new_application)

    return new_application

# Get current user's applications
@router.get("/", response_model=list[schemas.ApplicationResponse])
def get_my_applications(
    email: str = Depends(get_current_user_email),
    db: Session = Depends(get_db)
):
    user = db.query(models.User).filter(models.User.email == email).first()

    # If admin → return ALL applications
    if user.role == "admin":
        return db.query(models.Application).all()

    # Otherwise → return only user's applications
    return db.query(models.Application).filter(
        models.Application.owner_id == user.id
    ).all()



from fastapi import HTTPException

# Update application
@router.put("/{application_id}", response_model=schemas.ApplicationResponse)
def update_application(
    application_id: int,
    application: schemas.ApplicationCreate,
    email: str = Depends(get_current_user_email),
    db: Session = Depends(get_db)
):
    user = db.query(models.User).filter(models.User.email == email).first()

    app_obj = db.query(models.Application).filter(
        models.Application.id == application_id,
        models.Application.owner_id == user.id
    ).first()

    if not app_obj:
        raise HTTPException(status_code=404, detail="Application not found")

    app_obj.title = application.title
    app_obj.description = application.description

    db.commit()
    db.refresh(app_obj)
    return app_obj


# Delete application
@router.delete("/{application_id}")
def delete_application(
    application_id: int,
    email: str = Depends(get_current_user_email),
    db: Session = Depends(get_db)
):
    user = db.query(models.User).filter(models.User.email == email).first()

    app_obj = db.query(models.Application).filter(
        models.Application.id == application_id,
        models.Application.owner_id == user.id
    ).first()

    if not app_obj:
        raise HTTPException(status_code=404, detail="Application not found")

    db.delete(app_obj)
    db.commit()

    return {"message": "Application deleted successfully"}
