from pydantic_settings import BaseSettings


class EnvironmentVariables(BaseSettings):
    WAPI_BACKEND_ENV: str
    DATABASE_NAME: str
    DATABASE_USER: str
    DATABASE_PASSWORD: str
    DATABASE_HOST: str
    DATABASE_PORT: int
    CACHE_HOST: str
    CACHE_PORT: int
    SECRET_KEY: str
    ALGORITHM: str
    TOKEN_EXPIRE_AFTER_MINS: int
    SENTRY_ENDPOINT: str
    RABBITMQ_DEFAULT_PASS: str
    RABBITMQ_DEFAULT_USER: str
    RABBITMQ_DEFAULT_VHOST: str
    RABBITMQ_DEFAULT_PORT: int
    CREDENTIALS_PATH: str = "/creds"

    class Config:
        env_file = ".env"


envVars = EnvironmentVariables()
