from fastapi import APIRouter, Depends
from app.db.schema.user_schema import UserReadSchema
from app.utils.protect_route import get_current_user


userRouter = APIRouter()


@userRouter.get("", status_code=200, response_model=UserReadSchema)
def get_me(user: UserReadSchema = Depends(get_current_user)):
    try:
        return user
    except Exception as error:
        print(error)
        raise error


