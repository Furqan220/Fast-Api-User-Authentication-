from fastapi import APIRouter, Depends
from app.db.schema.user_schema import (
    UserLoginSchema,
    UserCreateSchema,
    UserWithTokenSchema,
    UserReadSchema,
)
from app.services.user_services import UserServices
from app.core.database import get_db
from sqlalchemy.orm import Session


authRouter = APIRouter()


@authRouter.post("/login", status_code=200, response_model=UserWithTokenSchema)
def user_login(userLoginRequest: UserLoginSchema, session: Session = Depends(get_db)):
    try:
        return UserServices(session=session).login(login_details=userLoginRequest)
    except Exception as error:
        print(error)
        raise error


@authRouter.post("/signup", status_code=200, response_model=UserReadSchema)
def user_signup(
    user_signup_details: UserCreateSchema, session: Session = Depends(get_db)
):
    try:
        return UserServices(session=session).signup(user_data=user_signup_details)
    except Exception as error:
        print(error)
        raise error
