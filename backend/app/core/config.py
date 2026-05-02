import os
from dotenv import load_dotenv

load_dotenv()


class Settings:

    database_url: str = os.getenv(
        "DATABASE_URL",
        "postgresql+asyncpg://macbook:cacheese@127.0.0.1:5432/cacheese_development",
    )
    database_url_test: str = os.getenv(
        "DATABASE_URL_TEST",
        "postgresql+asyncpg://macbook:cacheese@127.0.0.1:5432/cacheese_test",
    )
    app_env: str = os.getenv("APP_ENV", "development")

    @property
    def is_test(self) -> bool:
        return self.app_env == "test"


settings = Settings()