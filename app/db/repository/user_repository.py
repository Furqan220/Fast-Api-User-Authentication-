from app.db.repository.base_repository import BaseRepository
from app.db.schema.user_schema import (
    UserCreateSchema,
    UserReadSchema,
    UserUpdateSchema,
    UserLoginSchema,
)
from app.db.model.user import User


class UserRespository(BaseRepository):

    def create_user(self, userCreateSchema: UserCreateSchema):
        # creating user
        newUser = User(**userCreateSchema.model_dump(exclude_none=True))

        # saving user in db
        self.session.add(newUser)
        self.session.commit()
        self.session.refresh(newUser)

        # return saved user
        return newUser

    def user_exist_by_email(self, email: str) -> bool:
        user = self.session.query(User).filter_by(email=email).first()
        return bool(user)

    def get_user_by_email(self, email: str) -> User | None:
        user = self.session.query(User).filter_by(email=email).first()
        return user

    def get_user_by_id(self, id: int) -> User | None:
        user = self.session.query(User).filter_by(id=id).first()
        return user
