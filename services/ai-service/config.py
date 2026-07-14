import os

class Settings:
    DATABASE_URL: str = os.getenv("DATABASE_URL", "postgresql://loknet_admin:loknet_secure_pass@localhost:5432/loknet_db")
    JWT_SECRET: str = os.getenv("JWT_SECRET", "super_secret_auth_identity_signing_key_production_grade")
    JWT_ALGORITHM: str = "HS256"
    EMBEDDING_MODEL: str = "all-MiniLM-L6-v2"
    COMPLAINT_SERVICE_URL: str = os.getenv("COMPLAINT_SERVICE_URL", "http://localhost:8006")
    PROJECT_SERVICE_URL: str = os.getenv("PROJECT_SERVICE_URL", "http://localhost:8007")

settings = Settings()
