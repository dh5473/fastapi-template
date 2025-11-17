from functools import lru_cache

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    OPENAI_API_KEY: str


@lru_cache()
def get_settings() -> Settings:
    return Settings()
