from pydantic_settings import BaseSettings
from pydantic import Field

class Settings(BaseSettings):
    debug: bool = Field(False, env="DEBUG")

    postgres_user: str = Field("root", env="POSTGRES_USER")
    postgres_password: str = Field("example", env="POSTGRES_PASSWORD")
    postgres_server: str = Field("db", env="POSTGRES_SERVER")
    postgres_port: str = Field("5432", env="POSTGRES_PORT")
    postgres_db: str = Field("sudoku", env="POSTGRES_DB")
    cors_origins: str = Field("localhost:8080,frontend:5173", env="CORS_ORIGINS")

    class Config:
        env_prefix = ""
        case_sensitive = False


    @property
    def database_url(self) -> str:
        return f"postgresql+psycopg://{self.postgres_user}:{self.postgres_password}@{self.postgres_server}:{self.postgres_port}/{self.postgres_db}"

settings = Settings()
