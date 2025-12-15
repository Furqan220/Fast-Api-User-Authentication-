from fastapi import HTTPException, Depends, Header, status
from sqlalchemy.orm import Session
from app.db.schema.user_schema import UserReadSchema
from app.core.security.auth_handler import AuthHandler
from app.core.database import get_db
from app.services.user_services import UserServices
from typing import Annotated
from decouple import config


AUTH_PREFIX = str(config("AUTH_PREFIX"))


def get_current_user(
    session: Session = Depends(get_db),
    authorization: Annotated[str | None, Header()] = None,
):
    auth_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token"
    )

    print(authorization)

    if not authorization:
        raise auth_exception
    if not authorization.startswith(AUTH_PREFIX):
        raise auth_exception

    payload = AuthHandler.decode_token(token=authorization[len(AUTH_PREFIX) :])

    if payload and payload["user_id"]:
        user = UserServices(session=session).get_user_by_id(payload["user_id"])
        return UserReadSchema(
            id=user.id,
            name=user.name,
            email=user.email,
        )

    raise auth_exception
