from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException
from faststream.nats.message import NatsMessage
from pydantic import UUID4
from starlette.status import HTTP_200_OK, HTTP_201_CREATED, HTTP_204_NO_CONTENT, HTTP_503_SERVICE_UNAVAILABLE

from src.api.v1.services.user import UserService
from src.schemas.user import (
    CreateUserRequest,
    CreateUserResponse,
    UserDB,
    UserResponse, UserStatsRequest, UserStatsResponse,
)
from src.fast_stream import broker

router = APIRouter(prefix='/user')


@router.post(
    path='/',
    status_code=HTTP_201_CREATED,
)
async def create_user(
    user: CreateUserRequest,
    service: Annotated[UserService, Depends()],
) -> CreateUserResponse:
    created_user: UserDB = await service.create_user(user)
    await broker.publish(
        subject="user_registered",
        message=user.email,
    )
    return CreateUserResponse(payload=created_user)


@router.get(
    path='/{user_id}',
    status_code=HTTP_200_OK,
)
async def get_user(
    user_id: UUID4,
    service: Annotated[UserService, Depends()],
) -> UserResponse:
    user: UserDB = await service.get_user_by_id(user_id)

    return UserResponse(payload=user)


@router.get('/user/{user_id}/info')
async def get_user_info(
    user_id: UUID4,
    service: Annotated[UserService, Depends()],
) -> UserStatsResponse:
    user: UserDB = await service.get_user_by_id(user_id)

    msg = UserStatsRequest(**user.model_dump())
    subject = f'user.{user_id}.stats'
    try:
        response: NatsMessage = await broker.request(
            message=msg.model_dump(mode='json'),
            subject=subject,
            timeout=1,
        )
    except TimeoutError:
        raise HTTPException(
            status_code=HTTP_503_SERVICE_UNAVAILABLE,
            detail="Request timed out."
        )
    return UserStatsResponse.model_validate_json(response.body)


@router.delete(
    path='/{user_id}',
    status_code=HTTP_204_NO_CONTENT,
)
async def delete_user(
    user_id: UUID4,
    service: Annotated[UserService, Depends()],
) -> None:
    await service.delete_user(user_id)
