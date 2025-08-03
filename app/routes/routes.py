from fastapi import APIRouter, status, Depends
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session

from app.dependes import get_db_session

from app.models.user.create_user_model import CreateUserModel

from app.services.user.create_user_service import CreateUserService

router = APIRouter()

@router.post("/register")
def register_user(user: CreateUserModel, db: Session = Depends(get_db_session)):
    
    uc = CreateUserService(db = db)
    message = uc.create_user(user=user)
    
    return JSONResponse(
        content = message,
        status_code = status.HTTP_201_CREATED
    )