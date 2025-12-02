from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from src.models import BaseModel
from src.models.mixins import UuidPkMixin, CreatedAtMixin
from src.schemas.user import UserDB


class UserModel(
    BaseModel,
    UuidPkMixin,
    CreatedAtMixin,
):
    __tablename__ = 'users'

    full_name: Mapped[str] = mapped_column(
        String(100),
        comment='Имя и фамилия пользователя.',
    )
    email: Mapped[str] = mapped_column(
        String(120),
        unique=True,
        comment='Электронная почта пользователя.',
    )

    def to_schema(
        self,
    ) -> UserDB:
        return UserDB(**self.__dict__)
