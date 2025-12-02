from pydantic import UUID4, BaseModel, EmailStr, Field

from src.schemas.response import BaseCreateResponse, BaseResponse


class UserID(BaseModel):
    id: UUID4


class CreateUserRequest(BaseModel):
    full_name: str = Field(max_length=100)
    email: EmailStr


class UserDB(UserID, CreateUserRequest):
    pass


class CreateUserResponse(BaseCreateResponse):
    payload: UserDB


class UserResponse(BaseResponse):
    payload: UserDB


class UserStatsRequest(UserDB):
    pass


class UserStats(UserStatsRequest):
    tasks_executor_count: int
    tasks_watching_count: int


class UserStatsResponse(BaseResponse):
    payload: UserStats
