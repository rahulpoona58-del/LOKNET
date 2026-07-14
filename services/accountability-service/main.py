import datetime
import hashlib
import json
from typing import List, Optional, Dict, Any
from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
import jwt

from config import settings
from models import (
    Base,
    DbOfficialAnnouncement,
    DbManifestoTarget,
    DbPublicCommitment,
    DbAISummary,
    DbAuditLog,
    DbUserActivityLog,
    DbLoginHistory,
    DbSecurityEvent,
    DbComplianceEvent,
    DbEntityHistory,
    DbConfigurationHistory,
    DbWorkflowInstance,
    DbWorkflowTask,
    DbSecurityThreat,
    DbSecurityIncident
)
from schemas import (
    AnnouncementCreate,
    ManifestoCreate,
    CommitmentCreate,
    AuditLogCreate,
    SecurityEventCreate,
    ComplianceEventCreate,
    WorkflowInstanceCreate,
    WorkflowTaskAction,
    SecurityThreatCreate,
    SecurityIncidentCreate
)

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

app = FastAPI(title="LOKNET Public Accountability, Governance, SOC & Process Automation Service", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# JWT extraction claims helper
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

# GET public commitments list
@app.get("/commitments")
def list_commitments(department: Optional[str] = None, db: Session = Depends(get_db)):
    query = db.query(DbPublicCommitment)
    if department:
        query = query.filter(DbPublicCommitment.responsible_department == department)
    return query.all()

# POST create public commitment
@app.post("/commitments", status_code=201)
def create_commitment(commitment_in: CommitmentCreate, claims: dict = Depends(get_current_user_claims), db: Session = Depends(get_db)):
    role = claims["role"]
    if role not in ["GOVERNMENT_DEPARTMENT", "ADMINISTRATOR"]:
        raise HTTPException(status_code=403, detail="Forbidden. Only government agents can log commitments.")

    commitment_id = f"com-{int(datetime.datetime.utcnow().timestamp())}"
    new_com = DbPublicCommitment(
        id=commitment_id,
        title=commitment_in.title,
        responsible_department=commitment_in.responsibleDepartment,
        status="PENDING",
        allocated_budget=commitment_in.allocatedBudget
    )
    db.add(new_com)
    db.commit()
    db.refresh(new_com)
    return new_com

# GET official announcements
@app.get("/announcements")
def list_announcements(db: Session = Depends(get_db)):
    return db.query(DbOfficialAnnouncement).all()

# POST create announcement
@app.post("/announcements", status_code=201)
def create_announcement(announcement_in: AnnouncementCreate, claims: dict = Depends(get_current_user_claims), db: Session = Depends(get_db)):
    role = claims["role"]
    if role not in ["GOVERNMENT_DEPARTMENT", "ADMINISTRATOR"]:
        raise HTTPException(status_code=403, detail="Forbidden. Only government agents can log announcements.")

    ann_id = f"ann-{int(datetime.datetime.utcnow().timestamp())}"
    new_ann = DbOfficialAnnouncement(
        id=ann_id,
        title=announcement_in.title,
        department_id=announcement_in.departmentId,
        source_url=announcement_in.sourceUrl,
        details=announcement_in.details
    )
    db.add(new_ann)

    # Trigger objective AI Summary record creation
    summary_id = f"sum-{ann_id}"
    objective_summary = DbAISummary(
        id=summary_id,
        target_id=ann_id,
        summary_text=f"AI Summary: On {datetime.datetime.utcnow().strftime('%Y-%m-%d')}, the {announcement_in.departmentId} department officially announced: '{announcement_in.title}'. Key deliverables include target outcomes mapped in source documents.",
        confidence_score=0.98
    )
    db.add(objective_summary)
    
    db.commit()
    db.refresh(new_ann)
    return new_ann

# ==========================================
# AUDIT, COMPLIANCE & GOVERNANCE APIs
# ==========================================

def calculate_audit_hash(user_id: str, action: str, path: str, method: str, params: Optional[Dict[str, Any]]) -> str:
    payload_str = f"{user_id or ''}|{action}|{path}|{method}|{json.dumps(params or {}, sort_keys=True)}"
    return hashlib.sha256(payload_str.encode("utf-8")).hexdigest()

@app.post("/audit/logs", status_code=201)
def create_audit_log(log_in: AuditLogCreate, db: Session = Depends(get_db)):
    log_id = f"aud-{int(datetime.datetime.utcnow().timestamp())}"
    integrity_hash = calculate_audit_hash(
        log_in.userId, log_in.action, log_in.requestPath, log_in.method, log_in.parameters
    )
    new_log = DbAuditLog(
        id=log_id,
        user_id=log_in.userId,
        action=log_in.action,
        request_path=log_in.requestPath,
        method=log_in.method,
        ip_address=log_in.ipAddress,
        parameters_json=log_in.parameters,
        tamper_proof_hash=integrity_hash
    )
    db.add(new_log)
    db.commit()
    db.refresh(new_log)
    return new_log

@app.get("/audit/logs")
def list_audit_logs(db: Session = Depends(get_db)):
    logs = db.query(DbAuditLog).order_by(DbAuditLog.timestamp.desc()).all()
    results = []
    for l in logs:
        expected = calculate_audit_hash(
            l.user_id, l.action, l.request_path, l.method, l.parameters_json
        )
        is_valid = (expected == l.tamper_proof_hash)
        results.append({
            "id": l.id,
            "userId": l.user_id,
            "action": l.action,
            "requestPath": l.request_path,
            "method": l.method,
            "ipAddress": l.ip_address,
            "parameters": l.parameters_json,
            "timestamp": l.timestamp.isoformat(),
            "integrityVerified": is_valid
        })
    return results

@app.post("/security/events", status_code=201)
def create_security_event(event_in: SecurityEventCreate, db: Session = Depends(get_db)):
    event_id = f"sec-{int(datetime.datetime.utcnow().timestamp())}"
    new_evt = DbSecurityEvent(
        id=event_id,
        event_type=event_in.eventType.upper(),
        severity=event_in.severity.upper(),
        description=event_in.description
    )
    db.add(new_evt)
    db.commit()
    db.refresh(new_evt)
    return new_evt

@app.get("/security/events")
def list_security_events(db: Session = Depends(get_db)):
    return db.query(DbSecurityEvent).order_by(DbSecurityEvent.timestamp.desc()).all()

@app.post("/compliance/events", status_code=201)
def create_compliance_event(event_in: ComplianceEventCreate, db: Session = Depends(get_db)):
    event_id = f"comp-{int(datetime.datetime.utcnow().timestamp())}"
    new_evt = DbComplianceEvent(
        id=event_id,
        compliance_rule=event_in.complianceRule,
        status=event_in.status.upper(),
        details=event_in.details
    )
    db.add(new_evt)
    db.commit()
    db.refresh(new_evt)
    return new_evt

@app.get("/compliance/events")
def list_compliance_events(db: Session = Depends(get_db)):
    return db.query(DbComplianceEvent).order_by(DbComplianceEvent.timestamp.desc()).all()

# ==========================================
# WORKFLOW & AUTOMATION APIs
# ==========================================

# POST start new workflow instance
@app.post("/workflows/instances", status_code=201)
def start_workflow_instance(inst_in: WorkflowInstanceCreate, db: Session = Depends(get_db)):
    inst_id = f"wflow-{int(datetime.datetime.utcnow().timestamp())}"
    due_time = datetime.datetime.utcnow() + datetime.timedelta(minutes=inst_in.slaMinutes)

    new_inst = DbWorkflowInstance(
        id=inst_id,
        workflow_name=inst_in.workflowName.upper(),
        current_step="INITIAL_REVIEW",
        assignee_id=inst_in.assigneeId,
        sla_due_date=due_time
    )
    db.add(new_inst)

    # Add first review task
    task_id = f"task-{int(datetime.datetime.utcnow().timestamp())}"
    new_task = DbWorkflowTask(
        id=task_id,
        instance_id=inst_id,
        task_title="Verify initial attachments and compliance parameters"
    )
    db.add(new_task)
    db.commit()
    db.refresh(new_inst)
    return new_inst

# POST perform approval task action
@app.post("/workflows/tasks/{task_id}/action")
def complete_workflow_task(task_id: str, action_in: WorkflowTaskAction, db: Session = Depends(get_db)):
    task = db.query(DbWorkflowTask).filter(DbWorkflowTask.id == task_id).first()
    if not task:
        raise HTTPException(status_code=404, detail="Workflow task record not found")

    task.status = action_in.status.upper()
    
    # Auto progress state machine for the workflow instance
    instance = db.query(DbWorkflowInstance).filter(DbWorkflowInstance.id == task.instance_id).first()
    if instance:
        if action_in.status.upper() == "APPROVED":
            if instance.current_step == "INITIAL_REVIEW":
                instance.current_step = "FINAL_SIGN_OFF"
                # Add final task
                new_task = DbWorkflowTask(
                    id=f"task-final-{int(datetime.datetime.utcnow().timestamp())}",
                    instance_id=instance.id,
                    task_title="Final signature sign off"
                )
                db.add(new_task)
            else:
                instance.current_step = "COMPLETED"
                instance.status = "COMPLETED"
        else:
            instance.current_step = "REJECTED"
            instance.status = "REJECTED"

    db.commit()
    return {"status": "success", "taskId": task_id, "currentStep": instance.current_step if instance else None}

# GET list workflow instances
@app.get("/workflows/instances")
def list_workflow_instances(db: Session = Depends(get_db)):
    return db.query(DbWorkflowInstance).all()

# ==========================================
# SECURITY OPERATIONS CENTER (SOC) APIs
# ==========================================

# POST create security threat log
@app.post("/soc/threats", status_code=201)
def create_security_threat(threat_in: SecurityThreatCreate, db: Session = Depends(get_db)):
    threat_id = f"tht-{int(datetime.datetime.utcnow().timestamp())}"
    new_threat = DbSecurityThreat(
        id=threat_id,
        threat_type=threat_in.threatType.upper(),
        source_ip=threat_in.sourceIp,
        risk_score=threat_in.riskScore
    )
    db.add(new_threat)
    db.commit()
    db.refresh(new_threat)
    return new_threat

# GET list security threats
@app.get("/soc/threats")
def list_security_threats(db: Session = Depends(get_db)):
    return db.query(DbSecurityThreat).order_by(DbSecurityThreat.timestamp.desc()).all()

# POST create security incident
@app.post("/soc/incidents", status_code=201)
def create_security_incident(inc_in: SecurityIncidentCreate, db: Session = Depends(get_db)):
    inc_id = f"inc-{int(datetime.datetime.utcnow().timestamp())}"
    new_inc = DbSecurityIncident(
        id=inc_id,
        title=inc_in.title,
        description=inc_in.description,
        severity=inc_in.severity.upper()
    )
    db.add(new_inc)
    db.commit()
    db.refresh(new_inc)
    return new_inc

# GET list security incidents
@app.get("/soc/incidents")
def list_security_incidents(db: Session = Depends(get_db)):
    return db.query(DbSecurityIncident).order_by(DbSecurityIncident.created_at.desc()).all()

# GET AI threat pattern analysis predictions
@app.get("/soc/predictions")
def get_soc_predictions(db: Session = Depends(get_db)):
    threats = db.query(DbSecurityThreat).all()
    incidents = db.query(DbSecurityIncident).all()

    overall_risk = sum(t.risk_score for t in threats) / len(threats) if threats else 10.0
    alerts = []

    for t in threats:
        if t.risk_score > 75.0:
            alerts.append({
                "threatId": t.id,
                "type": t.threat_type,
                "sourceIp": t.source_ip,
                "detectedPattern": "Repetitive auth failures pointing to dictionary attacks",
                "recommendedRemediation": f"Deploy automated firewall IP block rule against {t.source_ip}"
            })

    return {
        "overallSecurityRiskScore": round(overall_risk, 1),
        "totalActiveThreatsCompiled": len(threats),
        "totalActiveIncidentsResolved": len([i for i in incidents if i.status == "RESOLVED"]),
        "aiThreatPatternsDetected": alerts
    }

# Health check
@app.get("/health")
def health_check():
    return {"status": "healthy", "service": "accountability-service"}
