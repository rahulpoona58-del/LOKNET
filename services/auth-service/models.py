import datetime
from sqlalchemy import Column, String, Boolean, DateTime, Integer, ForeignKey, Float
from sqlalchemy.orm import declarative_base

Base = declarative_base()

class DbUser(Base):
    __tablename__ = "users"
    id = Column(String, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    password_hash = Column(String, nullable=False)
    full_name = Column(String, nullable=False)
    role = Column(String, default="CITIZEN")
    is_verified = Column(Boolean, default=False)
    two_factor_enabled = Column(Boolean, default=False)
    two_factor_secret = Column(String, nullable=True)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.datetime.utcnow, onupdate=datetime.datetime.utcnow)
    deleted_at = Column(DateTime, nullable=True)

class DbUserSession(Base):
    __tablename__ = "user_sessions"
    id = Column(String, primary_key=True, index=True)
    user_id = Column(String, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    device_info = Column(String, nullable=False)
    ip_address = Column(String, nullable=False)
    refresh_token = Column(String, nullable=False)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
    expires_at = Column(DateTime, nullable=False)

class DbLoginHistory(Base):
    __tablename__ = "login_histories"
    id = Column(String, primary_key=True, index=True)
    user_id = Column(String, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    ip_address = Column(String, nullable=False)
    user_agent = Column(String, nullable=False)
    status = Column(String, nullable=False)  # SUCCESS or FAILED
    timestamp = Column(DateTime, default=datetime.datetime.utcnow)

class DbAccountLockout(Base):
    __tablename__ = "account_lockouts"
    id = Column(String, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    failed_attempts = Column(Integer, default=0)
    locked_until = Column(DateTime, nullable=True)

# ==========================================
# DIGITAL IDENTITY INTEGRATION SCHEMAS
# ==========================================
class DbIdentityVerification(Base):
    __tablename__ = "identity_verifications"
    id = Column(String, primary_key=True, index=True)
    user_id = Column(String, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    document_type = Column(String, nullable=False) # e.g. PASSPORT, NATIONAL_ID
    document_number = Column(String, nullable=False)
    verification_status = Column(String, default="PENDING", index=True) # PENDING, APPROVED, REJECTED
    confidence_score = Column(Float, default=1.0)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

class DbDigitalCertificate(Base):
    __tablename__ = "digital_certificates"
    id = Column(String, primary_key=True, index=True)
    user_id = Column(String, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    certificate_type = Column(String, nullable=False) # e.g. SSL_CLIENT, DIGITAL_SIGNATURE
    certificate_hash = Column(String, unique=True, nullable=False)
    is_revoked = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

class DbConsentRecord(Base):
    __tablename__ = "consent_records"
    id = Column(String, primary_key=True, index=True)
    user_id = Column(String, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    party_requested = Column(String, nullable=False)
    scope_permissions = Column(String, nullable=False) # e.g. READ_PROFILE, WRITE_METER
    granted_at = Column(DateTime, default=datetime.datetime.utcnow)

# ==========================================
# WORKFORCE & EMPLOYMENT SCHEMAS
# ==========================================
class DbJobListing(Base):
    __tablename__ = "job_listings"
    id = Column(String, primary_key=True, index=True)
    title = Column(String, nullable=False)
    company_name = Column(String, nullable=False)
    description = Column(String, nullable=False)
    required_skills = Column(String, nullable=False) # e.g. "Python, SQL"
    location = Column(String, nullable=False)
    posted_at = Column(DateTime, default=datetime.datetime.utcnow)

class DbSkillProgram(Base):
    __tablename__ = "skill_programs"
    id = Column(String, primary_key=True, index=True)
    title = Column(String, nullable=False)
    provider = Column(String, nullable=False)
    duration_weeks = Column(Integer, default=8)
    certificate_offered = Column(Boolean, default=True)
