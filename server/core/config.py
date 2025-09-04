from pydantic import Field
from pydantic_settings import BaseSettings
from typing import List

class Settings(BaseSettings):
    APP_NAME: str = Field(default="College Finder B Backend")
    COHERE_API_KEY: str = Field(default="")
    ALLOWED_ORIGINS: List[str] = Field(default=["*"])

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"

settings = Settings()
