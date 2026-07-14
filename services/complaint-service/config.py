import os

class Settings:
    DATABASE_URL: str = os.getenv("DATABASE_URL", "postgresql://loknet_admin:loknet_secure_pass@localhost:5432/loknet_db")
    JWT_SECRET: str = os.getenv("JWT_SECRET", "super_secret_auth_identity_signing_key_production_grade")
    JWT_ALGORITHM: str = "HS256"
    GIS_SERVICE_URL: str = os.getenv("GIS_SERVICE_URL", "http://localhost:8002")
    NOTIFICATION_SERVICE_URL: str = os.getenv("NOTIFICATION_SERVICE_URL", "http://localhost:8005")

settings = Settings()
