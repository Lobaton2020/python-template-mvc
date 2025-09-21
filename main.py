from app import create_app
import os
from dotenv import load_dotenv

load_dotenv()
env = os.getenv("ENV", "production")
app = create_app(env)
