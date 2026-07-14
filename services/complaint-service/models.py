import datetime
from sqlalchemy import Column, String, Float, DateTime, ForeignKey, JSON, Integer
from sqlalchemy.orm import declarative_base

Base = declarative_base()

class DbComplaint(Base):
    __tablename__ = "complaints"
    id = Column(String, primary_key=True, index=True)
    citizen_id = Column(String, nullable=False, index=True)
    title = Column(String, nullable=False)
    description = Column(String, nullable=False)
    category = Column(String, nullable=False) # WATER, ELECTRICITY, TRAFFIC, WASTE, ROADS, DISASTER
    status = Column(String, default="SUBMITTED") # SUBMITTED, ASSIGNED, IN_RESOLVING, RESOLVED, REJECTED
    priority = Column(String, default="MEDIUM") # LOW, MEDIUM, HIGH, CRITICAL
    latitude = Column(Float, nullable=False)
    longitude = Column(Float, nullable=False)
    assigned_department = Column(String, nullable=True)
    ai_classification_metadata = Column(JSON, nullable=True)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.datetime.utcnow, onupdate=datetime.datetime.utcnow)
    deleted_at = Column(DateTime, nullable=True)

class DbComplaintEvidence(Base):
    __tablename__ = "complaint_evidences"
    id = Column(String, primary_key=True, index=True)
    complaint_id = Column(String, ForeignKey("complaints.id", ondelete="CASCADE"), nullable=False)
    media_url = Column(String, nullable=False)
    media_type = Column(String, nullable=False) # IMAGE, VIDEO, VOICE, DOCUMENT
    gps_latitude = Column(Float, nullable=True)
    gps_longitude = Column(Float, nullable=True)
    uploaded_at = Column(DateTime, default=datetime.datetime.utcnow)

class DbComplaintTimeline(Base):
    __tablename__ = "complaint_timelines"
    id = Column(String, primary_key=True, index=True)
    complaint_id = Column(String, ForeignKey("complaints.id", ondelete="CASCADE"), nullable=False)
    status = Column(String, nullable=False)
    notes = Column(String, nullable=True)
    changed_by = Column(String, nullable=False)
    changed_at = Column(DateTime, default=datetime.datetime.utcnow)

# ==========================================
# CITIZEN PARTICIPATION PLATFORM SCHEMAS
# ==========================================
class DbCommunitySuggestion(Base):
    __tablename__ = "community_suggestions"
    id = Column(String, primary_key=True, index=True)
    citizen_id = Column(String, nullable=False, index=True)
    title = Column(String, nullable=False)
    content = Column(String, nullable=False)
    votes_count = Column(Integer, default=0)
    category = Column(String, default="GENERAL", index=True)
    status = Column(String, default="OPEN", index=True) # OPEN, ARCHIVED
    sentiment_score = Column(Float, default=0.0) # Sentiment analysis score (-1 to 1)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

class DbCommunityPoll(Base):
    __tablename__ = "community_polls"
    id = Column(String, primary_key=True, index=True)
    title = Column(String, nullable=False)
    options_json = Column(JSON, nullable=False) # e.g. ["Option A", "Option B"]
    votes_json = Column(JSON, nullable=True) # e.g. {"Option A": 12, "Option B": 4}
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

# ==========================================
# PUBLIC SURVEYS & VOTING SCHEMAS
# ==========================================
class DbPublicSurvey(Base):
    __tablename__ = "public_surveys"
    id = Column(String, primary_key=True, index=True)
    title = Column(String, nullable=False)
    scope = Column(String, default="CITY_WIDE", index=True) # CITY_WIDE, WARD_12
    questions_json = Column(JSON, nullable=False) # e.g. [{"question": "text", "type": "MULTIPLE_CHOICE"}]
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

class DbSurveyResponse(Base):
    __tablename__ = "survey_responses"
    id = Column(String, primary_key=True, index=True)
    survey_id = Column(String, ForeignKey("public_surveys.id", ondelete="CASCADE"), nullable=False)
    responses_json = Column(JSON, nullable=False)
    citizen_id = Column(String, nullable=True, index=True) # Null represents anonymous response
    submitted_at = Column(DateTime, default=datetime.datetime.utcnow)
