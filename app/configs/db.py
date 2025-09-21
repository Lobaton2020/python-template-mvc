import os

DATABASE_CONFIG = {
    "connections": {
        "default": {
            "engine": "tortoise.backends.mysql",
            "credentials": {
                "host": os.getenv("DB_HOST", "localhost"),
                "port": int(os.getenv("DB_PORT", "3306")),
                "user": os.getenv("DB_USER", "root"),
                "password": os.getenv("DB_PASSWORD", ""),
                "database": os.getenv("DB_NAME", "mvc_app"),
                "minsize": 1,
                "maxsize": 5,
                "charset": "utf8mb4",
                "echo": os.getenv("DEBUG", "False").lower() == "true"
            }
        }
    },
    "apps": {
        "models": {
            "models": ["app.models.users"],
            "default_connection": "default",
        }
    },
    "use_tz": False,
    "timezone": "UTC"
}

TORTOISE_ORM_CONFIG = {
    **DATABASE_CONFIG,
    "generate_schemas": True,
}


AERICH_CONFIG = {
    "tortoise_orm": TORTOISE_ORM_CONFIG,
    "location": "./migrations",
    "src_folder": "./",
}
