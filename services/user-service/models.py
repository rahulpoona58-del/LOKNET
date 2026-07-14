import datetime
from sqlalchemy import Column, String, Boolean, DateTime, Integer, ForeignKey, JSON
from sqlalchemy.orm import declarative_base

Base = declarative_base()

class DbUserPreference(Base):
    __tablename__ = "user_preferences"
    user_id = Column(String, primary_key=True, index=True)
    # Accessibility Settings
    high_contrast = Column(Boolean, default=False)
    font_size = Column(String, default="medium") # small, medium, large
    screen_reader_optimizations = Column(Boolean, default=False)
    # Notification Settings
    email_notifications = Column(Boolean, default=True)
    push_notifications = Column(Boolean, default=True)
    alert_categories = Column(JSON, default=lambda: ["WATER", "ELECTRICITY", "TRAFFIC", "WASTE", "ROADS", "DISASTER"])
    # Privacy Settings
    share_location = Column(Boolean, default=True)
    profile_visibility = Column(String, default="public") # public, anonymous

class DbCitizenProfile(Base):
    __tablename__ = "citizen_profiles"
    user_id = Column(String, primary_key=True, index=True)
    phone_number = Column(String, nullable=True)
    residential_area = Column(String, nullable=True)
    avatar_url = Column(String, nullable=True)

class DbGovDepartmentProfile(Base):
    __tablename__ = "gov_department_profiles"
    user_id = Column(String, primary_key=True, index=True)
    agency_name = Column(String, nullable=False)
    department_code = Column(String, nullable=False)
    office_address = Column(String, nullable=True)

class DbNGOProfile(Base):
    __tablename__ = "ngo_profiles"
    user_id = Column(String, primary_key=True, index=True)
    organization_name = Column(String, nullable=False)
    registration_number = Column(String, nullable=False)
    focus_sectors = Column(JSON, default=list)

class DbBusinessProfile(Base):
    __tablename__ = "business_profiles"
    user_id = Column(String, primary_key=True, index=True)
    company_name = Column(String, nullable=False)
    tax_id = Column(String, nullable=False)
    industry = Column(String, nullable=True)

class DbResearcherProfile(Base):
    __tablename__ = "researcher_profiles"
    user_id = Column(String, primary_key=True, index=True)
    institution = Column(String, nullable=False)
    academic_focus = Column(String, nullable=True)

class DbDeveloperProfile(Base):
    __tablename__ = "developer_profiles"
    user_id = Column(String, primary_key=True, index=True)
    github_handle = Column(String, nullable=True)
    tier = Column(String, default="FREE")

class DbSavedLocation(Base):
    __tablename__ = "saved_locations"
    id = Column(String, primary_key=True, index=True)
    user_id = Column(String, nullable=False, index=True)
    label = Column(String, nullable=False)
    latitude = Column(JSON, nullable=False)
    longitude = Column(JSON, nullable=False)

class DbSavedProject(Base):
    __tablename__ = "saved_projects"
    user_id = Column(String, primary_key=True, nullable=False)
    project_id = Column(String, primary_key=True, nullable=False)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
