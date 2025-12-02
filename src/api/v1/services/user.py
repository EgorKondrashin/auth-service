from typing import TYPE_CHECKING

from pydantic import UUID4

from src.schemas.user import CreateUserRequest, UserDB
from src.utils.constants import USER_NOT_FOUND_MSG
from src.utils.service import BaseService, transaction_mode

if TYPE_CHECKING:
    from src.models import UserModel


class UserService(BaseService):
    _repo: str = 'user'

    @transaction_mode
    async def create_user(
        self,
        user: CreateUserRequest,
    ) -> UserDB:
        created_user: UserModel = await self.uow.user.add_one_and_get_obj(**user.model_dump())
        return created_user.to_schema()

    @transaction_mode
    async def get_user_by_id(
        self,
        user_id: UUID4,
    ) -> UserDB:
        user: UserModel | None = await self.uow.user.get_by_filter_one_or_none(id=user_id)
        self.check_existence(obj=user, details=USER_NOT_FOUND_MSG)
        return user.to_schema()

    @transaction_mode
    async def delete_user(
        self,
        user_id: UUID4,
    ) -> None:
        await self.uow.user.delete_by_filter(id=user_id)
