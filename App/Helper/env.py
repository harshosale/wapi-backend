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
    CREDENTIALS_PATH: str = "/creds"
    SENTRY_ENDPOINT: str

    class Config:
        env_file = ".env"


envVars = EnvironmentVariables()
