from fastapi import APIRouter, Depends, Request
from dependency_injector.wiring import inject, Provide

from src.container import Container
from src.users.service import UserService


router = APIRouter(
    prefix="/api/v1/users",
    tags=["users"],
)


@router.post("")
@inject
async def create_user(
    request: Request,
    data: dict,
    user_service: UserService = Depends(Provide[Container.user_service]),
):
    return await user_service.create_user()
