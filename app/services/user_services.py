from app.db.schema.user_schema import (
    UserCreateSchema,
    UserReadSchema,
    UserLoginSchema,
    UserWithTokenSchema,
)
from sqlalchemy.orm import Session
from app.db.repository.user_repository import UserRespository
from app.core.security.hash_helper import HashHelper
from app.core.security.auth_handler import AuthHandler
from fastapi import HTTPException


class UserServices:
    def __init__(self, session: Session):
        self.__userRepo = UserRespository(session=session)

    def signup(self, user_data: UserCreateSchema) -> UserReadSchema:
        if self.__userRepo.user_exist_by_email(email=user_data.email):
            raise HTTPException(status_code=400, detail="User already exist")
        else:
            hashed_password = HashHelper.get_password_hash(
                plain_password=user_data.password
            )
            user_data.password = hashed_password
            newUser = self.__userRepo.create_user(userCreateSchema=user_data)
            if newUser:
                return newUser
            else:
                raise HTTPException(status_code=500, detail="Unable to process request")

    def login(self, login_details: UserLoginSchema) -> UserWithTokenSchema:
        user = self.__userRepo.get_user_by_email(email=login_details.email)
        if not user:
            raise HTTPException(status_code=404, detail="User not found")

        if not HashHelper.verify_password(
            plain_password=login_details.password, hashed_password=user.password
        ):
            raise HTTPException(status_code=400, detail="Incorrect password")

        token = AuthHandler.sign_jwt(user_id=user.id)

        if not token:
            raise HTTPException(status_code=500, detail="Unable to process request")

        return UserWithTokenSchema(token=token)    
    
    def get_user_by_id(self,user_id:int):
        user = self.__userRepo.get_user_by_id(user_id)
        if user:
            return user
        raise HTTPException(status_code=400, detail="User is not available")
            
        
