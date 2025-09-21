from app.schemas.users import users_response
from app.services.users import UserService
from fastapi import APIRouter
from app.schemas.users import users_request

user_service = UserService()
users_router = APIRouter()

@users_router.get("", response_model=list[users_response])
async def get_users(skip: int = 0, limit: int = 100):
    return await user_service.get_users(skip, limit)

@users_router.post("")
async def create_user(user: users_request):
    await user_service.create_user(user)
    return {"message": "User created successfully"}
