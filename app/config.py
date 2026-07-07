import os
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    APP_NAME: str = "Meri Fasal AIoT Backend"
    DEBUG: bool = True

    # AI Config
    SARVAM_API_KEY: str = os.getenv("SARVAM_API_KEY", "")

    # Demo Scenarios
    DEFAULT_SCENARIO: str = "SC-02"

    class Config:
        env_file = ".env"

settings = Settings()
