from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    """Application settings and configuration."""
    
    # MongoDB Configuration
    mongodb_url: str = "mongodb://localhost:27017"
    database_name: str = "iris_auth_db"
    
    # JWT Configuration
    secret_key: str = "your-secret-key-change-this-in-production"
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 30
    
    # Application Configuration
    app_name: str = "Iris Authentication System"
    app_version: str = "1.0.0"
    debug: bool = True
    
    # Iris Device Configuration
    iris_device_timeout: int = 10
    iris_matching_threshold: float = 0.85
    
    class Config:
        env_file = ".env"
        case_sensitive = False


settings = Settings()
