from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    DB_HOST: str = 'localhost'
    DB_PORT: int = 5432
    DB_USER: str = 'postgres'
    DB_PASSWORD: str = '7BXyECSbWRk6A'
    DB_NAME: str = 'todo_db'

    class Config:
        env_file = '.env'


settings = Settings()