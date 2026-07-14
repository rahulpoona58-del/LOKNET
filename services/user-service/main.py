import datetime
from typing import Optional
from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
import jwt

from config import settings
from models import (
    Base,
    DbUserPreference,
    DbCitizenProfile,
    DbGovDepartmentProfile,
    DbNGOProfile,
    DbBusinessProfile,
    DbResearcherProfile,
    DbDeveloperProfile,
    DbSavedProject
)
from schemas import PreferenceUpdate, CitizenProfileUpdate, GovProfileUpdate, SavedProjectCreate

# Engine & Session initialization
engine = create_engine(settings.DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Create tables directly in DB if not exist
Base.metadata.create_all(bind=engine)

# Auth token extraction
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")

# DB session dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

app = FastAPI(title="LOKNET User & Organization Management Service", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# JWT verification decoding
def get_current_user_claims(token: str = Depends(oauth2_scheme)) -> dict:
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, settings.JWT_SECRET, algorithms=[settings.JWT_ALGORITHM])
        email: str = payload.get("sub")
        role: str = payload.get("role")
        if email is None:
            raise credentials_exception
        return {"email": email, "role": role}
    except jwt.PyJWTError:
        raise credentials_exception

# GET user preferences
@app.get("/preferences")
def get_preferences(claims: dict = Depends(get_current_user_claims), db: Session = Depends(get_db)):
    email = claims["email"]
    pref = db.query(DbUserPreference).filter(DbUserPreference.user_id == email).first()
    if not pref:
        # Auto-create baseline preferences
        pref = DbUserPreference(user_id=email)
        db.add(pref)
        db.commit()
        db.refresh(pref)
    return pref

# PUT user preferences
@app.put("/preferences")
def update_preferences(pref_in: PreferenceUpdate, claims: dict = Depends(get_current_user_claims), db: Session = Depends(get_db)):
    email = claims["email"]
    pref = db.query(DbUserPreference).filter(DbUserPreference.user_id == email).first()
    if not pref:
        pref = DbUserPreference(user_id=email)
        db.add(pref)

    # Apply modifications
    if pref_in.highContrast is not None:
        pref.high_contrast = pref_in.highContrast
    if pref_in.fontSize is not None:
        pref.font_size = pref_in.fontSize
    if pref_in.screenReaderOptimizations is not None:
        pref.screen_reader_optimizations = pref_in.screenReaderOptimizations
    if pref_in.emailNotifications is not None:
        pref.email_notifications = pref_in.emailNotifications
    if pref_in.pushNotifications is not None:
        pref.push_notifications = pref_in.pushNotifications
    if pref_in.alertCategories is not None:
        pref.alert_categories = pref_in.alertCategories
    if pref_in.shareLocation is not None:
        pref.share_location = pref_in.shareLocation
    if pref_in.profileVisibility is not None:
        pref.profile_visibility = pref_in.profileVisibility

    db.commit()
    db.refresh(pref)
    return pref

# GET user profile details
@app.get("/profile")
def get_profile(claims: dict = Depends(get_current_user_claims), db: Session = Depends(get_db)):
    email = claims["email"]
    role = claims["role"]

    if role == "CITIZEN":
        profile = db.query(DbCitizenProfile).filter(DbCitizenProfile.user_id == email).first()
        if not profile:
            profile = DbCitizenProfile(user_id=email)
            db.add(profile)
            db.commit()
            db.refresh(profile)
        return {"role": role, "profile": profile}

    elif role == "GOVERNMENT_DEPARTMENT":
        profile = db.query(DbGovDepartmentProfile).filter(DbGovDepartmentProfile.user_id == email).first()
        return {"role": role, "profile": profile}

    # Fallback response for other roles
    return {"role": role, "profile": {"user_id": email}}

# PUT citizen profile details
@app.put("/profile/citizen")
def update_citizen_profile(profile_in: CitizenProfileUpdate, claims: dict = Depends(get_current_user_claims), db: Session = Depends(get_db)):
    email = claims["email"]
    role = claims["role"]
    if role != "CITIZEN":
        raise HTTPException(status_code=403, detail="Only citizens can modify citizen profiles")

    profile = db.query(DbCitizenProfile).filter(DbCitizenProfile.user_id == email).first()
    if not profile:
        profile = DbCitizenProfile(user_id=email)
        db.add(profile)

    if profile_in.phoneNumber is not None:
        profile.phone_number = profile_in.phoneNumber
    if profile_in.residentialArea is not None:
        profile.residential_area = profile_in.residentialArea
    if profile_in.avatarUrl is not None:
        profile.avatar_url = profile_in.avatarUrl

    db.commit()
    db.refresh(profile)
    return profile

# Health check
@app.get("/health")
def health_check():
    return {"status": "healthy", "service": "user-service"}
