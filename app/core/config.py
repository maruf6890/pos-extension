# Environment variables and settings
import os
from dotenv import load_dotenv

load_dotenv()
class Settings:
    DB_USER: str = os.getenv("DB_USER", "your_user")
    DB_PASSWORD: str = os.getenv("DB_PASSWORD", "your_password")
    DB_HOST: str = os.getenv("DB_HOST", "localhost")
    DB_PORT: int = int(os.getenv("DB_PORT", 3306))
    DB_NAME: str = os.getenv("DB_NAME", "your_database_name")
    SECRET_KEY: str = os.getenv("SECRET_KEY", "your_super_secret_key")
    
settings = Settings()