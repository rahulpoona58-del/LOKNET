import os

class Settings:
    DATABASE_URL: str = os.getenv("DATABASE_URL", "postgresql://loknet_admin:loknet_secure_pass@localhost:5432/loknet_db")
    JWT_SECRET: str = os.getenv("JWT_SECRET", "super_secret_auth_identity_signing_key_production_grade")
    JWT_ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 15
    REFRESH_TOKEN_EXPIRE_DAYS: int = 7
    MAX_LOGIN_ATTEMPTS: int = 5
    LOCKOUT_DURATION_MINUTES: int = 30
    REDIS_HOST: str = os.getenv("REDIS_HOST", "localhost")
    REDIS_PORT: int = int(os.getenv("REDIS_PORT", 6379))

settings = Settings()
