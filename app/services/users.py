from app.models.users import User
from app.schemas.users import users_request

class UserService:
    async def get_users(self, skip: int = 0, limit: int = 100):
        return await User.all().offset(skip).limit(limit)
    
    async def get_user_by_id(self, user_id: int):
        return await User.get(id=user_id)

    async def create_user(self, user: users_request):
        await User.create(**user.dict())
        