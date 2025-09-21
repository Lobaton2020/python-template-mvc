from app.models.users import User
from tortoise.contrib.pydantic import pydantic_model_creator

users_response = pydantic_model_creator(User, name="UserResponse", exclude=("password",))
users_request = pydantic_model_creator(User, name="UserRequest", exclude=("id", "created_at", "updated_at"))

