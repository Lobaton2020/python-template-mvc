from fastapi import FastAPI
from app.views.users import users_router
from tortoise.contrib.fastapi import register_tortoise
from app.configs.db import DATABASE_CONFIG

ROUTES = (
    ("/users", users_router),
)

def register_routes(app: FastAPI):
    for url, router in ROUTES:
        app.include_router(router, prefix=url)

def register_db(app: FastAPI, env: str) -> None:
    register_tortoise(
        app,
        config=DATABASE_CONFIG,
        generate_schemas= True,
        add_exception_handlers=True,
    )

def create_app(env: str):
    app = FastAPI()
    
    register_routes(app)
    register_db(app, env)
    return app