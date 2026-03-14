from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    MONGODB_URL: str = "mongodb://localhost:27017/healthguard"
    JWT_SECRET: str = "super_secret_dev_key_123"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    ENV: str = "development"

    # This tells Pydantic to ignore any extra variables (like VITE_API_URL) in the .env file
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

settings = Settings()