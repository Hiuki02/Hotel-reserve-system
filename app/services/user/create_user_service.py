from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from passlib.context import CryptContext

from app.schemas.schemas import UserSchema
from app.models.user.create_user_model import CreateUserModel

crypt_context = CryptContext(schemes=["sha256_crypt"])

class CreateUserService:
    def __init__ (self, db: Session):
        self.db = db
        
    def create_user(self, user: CreateUserModel):
        user_model = UserSchema(
            username = user.username,
            email = user.email,
            password = crypt_context.hash(user.password)
        )
        try:
            self.db.add(user_model)
            self.db.commit()
            return "User created successfully"
        except IntegrityError:
            self.db.rollback()
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Username or email already exists"
            )