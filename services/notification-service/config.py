import os

class Settings:
    DATABASE_URL: str = os.getenv("DATABASE_URL", "postgresql://loknet_admin:loknet_secure_pass@localhost:5432/loknet_db")
    JWT_SECRET: str = os.getenv("JWT_SECRET", "super_secret_auth_identity_signing_key_production_grade")
    JWT_ALGORITHM: str = "HS256"
    REDIS_URL: str = os.getenv("REDIS_URL", "redis://localhost:6379/0")
    
    # Mock SMTP & API Gateways
    SMTP_HOST: str = os.getenv("SMTP_HOST", "localhost")
    SMTP_PORT: int = int(os.getenv("SMTP_PORT", 1025))
    TWILIO_SMS_SID: str = os.getenv("TWILIO_SMS_SID", "mock_sid_value")
    TWILIO_SMS_TOKEN: str = os.getenv("TWILIO_SMS_TOKEN", "mock_token_value")

settings = Settings()
