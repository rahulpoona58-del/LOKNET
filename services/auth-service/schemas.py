from typing import Optional
from pydantic import BaseModel, EmailStr

class UserCreate(BaseModel):
    email: EmailStr
    password: str
    fullName: str
    role: Optional[str] = "CITIZEN"

class UserOut(BaseModel):
    id: str
    email: EmailStr
    fullName: str
    role: str
    isVerified: bool

class Token(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str

class TwoFactorVerify(BaseModel):
    token: str

class PasswordResetRequest(BaseModel):
    email: EmailStr

class PasswordResetConfirm(BaseModel):
    email: EmailStr
    reset_token: str
    new_password: str

# ==========================================
# DIGITAL IDENTITY INTEGRATION SCHEMAS
# ==========================================
class IdentityVerifyRequest(BaseModel):
    documentType: str # PASSPORT, NATIONAL_ID
    documentNumber: str

class CertificateIssueRequest(BaseModel):
    certificateType: str

class ConsentGrantRequest(BaseModel):
    partyRequested: str
    scopePermissions: str

# ==========================================
# WORKFORCE & EMPLOYMENT SCHEMAS
# ==========================================
class JobListingCreate(BaseModel):
    title: str
    companyName: str
    description: str
    requiredSkills: str
    location: str

class SkillProgramCreate(BaseModel):
    title: str
    provider: str
    durationWeeks: int
    certificateOffered: bool
