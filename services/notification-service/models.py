import datetime
from sqlalchemy import Column, String, Integer, DateTime, JSON
from sqlalchemy.orm import declarative_base

Base = declarative_base()

class DbNotificationTemplate(Base):
    __tablename__ = "notification_templates"
    id = Column(String, primary_key=True, index=True)
    name = Column(String, unique=True, index=True, nullable=False) # e.g. "complaint_status_update"
    subject_template = Column(String, nullable=False)
    body_template = Column(String, nullable=False)
    locale = Column(String, default="en") # en, kn, hi

class DbNotificationHistory(Base):
    __tablename__ = "notification_histories"
    id = Column(String, primary_key=True, index=True)
    user_id = Column(String, index=True, nullable=False)
    channel = Column(String, nullable=False) # EMAIL, SMS, PUSH, IN_APP, TELEGRAM
    status = Column(String, default="PENDING") # PENDING, SENT, FAILED
    delivery_status = Column(String, default="UNKNOWN") # DELIVERED, BOUNCED, READ
    retry_count = Column(Integer, default=0)
    payload = Column(JSON, nullable=True)
    sent_at = Column(DateTime, default=datetime.datetime.utcnow)
