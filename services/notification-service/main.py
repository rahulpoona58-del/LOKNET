import datetime
from typing import Dict, List, Optional
from fastapi import FastAPI, Depends, HTTPException, status, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
import jwt

from config import settings
from models import Base, DbNotificationTemplate, DbNotificationHistory
from schemas import TemplateCreate, NotificationSend

# Engine & Session initialization
engine = create_engine(settings.DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Create tables directly in DB if not exist
Base.metadata.create_all(bind=engine)

# DB session dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

app = FastAPI(title="LOKNET Alert & Notification Service", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# WebSocket Connections Manager
class ConnectionManager:
    def __init__(self):
        self.active_connections: Dict[str, List[WebSocket]] = {}

    async def connect(self, user_id: str, websocket: WebSocket):
        await websocket.accept()
        if user_id not in self.active_connections:
            self.active_connections[user_id] = []
        self.active_connections[user_id].append(websocket)

    def disconnect(self, user_id: str, websocket: WebSocket):
        if user_id in self.active_connections:
            self.active_connections[user_id].remove(websocket)
            if not self.active_connections[user_id]:
                del self.active_connections[user_id]

    async def send_personal_message(self, message: str, user_id: str):
        if user_id in self.active_connections:
            for connection in self.active_connections[user_id]:
                await connection.send_text(message)

manager = ConnectionManager()

# WebSocket subscription endpoint for real-time alerts
@app.websocket("/ws/alerts/{user_id}")
async def websocket_alerts_endpoint(websocket: WebSocket, user_id: str):
    await manager.connect(user_id, websocket)
    try:
        while True:
            # Keep connection open, receive dummy pings
            await websocket.receive_text()
    except WebSocketDisconnect:
        manager.disconnect(user_id, websocket)

# POST create template
@app.post("/templates", status_code=201)
def create_template(template_in: TemplateCreate, db: Session = Depends(get_db)):
    existing = db.query(DbNotificationTemplate).filter(DbNotificationTemplate.name == template_in.name, DbNotificationTemplate.locale == template_in.locale).first()
    if existing:
        raise HTTPException(status_code=400, detail="Template already exists for this locale")

    new_template = DbNotificationTemplate(
        id=f"t-{template_in.name}-{template_in.locale}",
        name=template_in.name,
        subject_template=template_in.subject_template,
        body_template=template_in.body_template,
        locale=template_in.locale
    )
    db.add(new_template)
    db.commit()
    db.refresh(new_template)
    return new_template

# POST send notification
@app.post("/send")
async def send_notification(notification_in: NotificationSend, db: Session = Depends(get_db)):
    # Fetch template
    template = db.query(DbNotificationTemplate).filter(DbNotificationTemplate.name == notification_in.templateName).first()
    if not template:
        raise HTTPException(status_code=404, detail="Notification template not found")

    # Render template variables
    subject = template.subject_template
    body = template.body_template
    for key, val in notification_in.variables.items():
        subject = subject.replace(f"{{{key}}}", val)
        body = body.replace(f"{{{key}}}", val)

    # Log initial audit history
    history = DbNotificationHistory(
        id=f"nh-{int(datetime.datetime.utcnow().timestamp())}",
        user_id=notification_in.userId,
        channel=notification_in.channel.upper(),
        payload={"subject": subject, "body": body},
        status="PENDING"
    )
    db.add(history)
    db.commit()

    # Route and execute delivery
    if notification_in.channel.upper() == "IN_APP":
        # Dispatch immediately to active websockets
        message_payload = f"ALERT: {subject} - {body}"
        await manager.send_personal_message(message_payload, notification_in.userId)
        history.status = "SENT"
        history.delivery_status = "DELIVERED"
        db.commit()
    else:
        # Mock Email/SMS/Telegram dispatcher
        history.status = "SENT"
        history.delivery_status = "DELIVERED"
        db.commit()

    return {
        "status": "success",
        "notificationId": history.id,
        "channel": history.channel,
        "delivery": history.delivery_status
    }

# GET delivery history
@app.get("/history/{user_id}", response_model=List[dict])
def get_history(user_id: str, db: Session = Depends(get_db)):
    logs = db.query(DbNotificationHistory).filter(DbNotificationHistory.user_id == user_id).all()
    return [
        {
            "id": log.id,
            "user_id": log.user_id,
            "channel": log.channel,
            "status": log.status,
            "delivery": log.delivery_status,
            "sent_at": log.sent_at.isoformat()
        } for log in logs
    ]

# Health check
@app.get("/health")
def health_check():
    return {"status": "healthy", "service": "notification-service"}
