from pydantic_settings import BaseSettings

class Settings(BaseSettings):

    DB_HOST: str = "localhost"
    DB_PORT: int = 3306
    DB_USER: str = "root"
    DB_PASSWORD: str = "Nandy0827"
    DB_NAME: str = "resume_ai"

    JWT_SECRET: str = "supersecretkey"
    JWT_ALGORITHM: str = "HS256"
    TOKEN_EXPIRE_MINUTES: int = 60

settings = Settings()
