import datetime
from sqlalchemy import Column, String, Float, DateTime, ForeignKey, JSON, Integer
from sqlalchemy.orm import declarative_base

Base = declarative_base()

class DbOfficialAnnouncement(Base):
    __tablename__ = "official_announcements"
    id = Column(String, primary_key=True, index=True)
    title = Column(String, nullable=False)
    department_id = Column(String, nullable=False, index=True)
    source_url = Column(String, nullable=False)
    details = Column(String, nullable=False)
    announced_date = Column(DateTime, default=datetime.datetime.utcnow)

class DbManifestoTarget(Base):
    __tablename__ = "manifesto_targets"
    id = Column(String, primary_key=True, index=True)
    political_party = Column(String, nullable=False, index=True)
    pledge_title = Column(String, nullable=False)
    details = Column(String, nullable=False)
    measurable_metrics = Column(JSON, nullable=True)
    current_status = Column(String, default="PENDING") # PENDING, IN_PROGRESS, COMPLETED

class DbPublicCommitment(Base):
    __tablename__ = "public_commitments"
    id = Column(String, primary_key=True, index=True)
    title = Column(String, nullable=False)
    responsible_department = Column(String, nullable=False, index=True)
    status = Column(String, default="PENDING") # PENDING, ACTIVE, COMPLETE, INCOMPLETE
    allocated_budget = Column(Float, nullable=True)
    target_completion_date = Column(DateTime, nullable=True)

class DbAISummary(Base):
    __tablename__ = "ai_summaries"
    id = Column(String, primary_key=True, index=True)
    target_id = Column(String, nullable=False, index=True) # References announcement or manifesto target
    summary_text = Column(String, nullable=False)
    confidence_score = Column(Float, default=1.0)
    last_updated = Column(DateTime, default=datetime.datetime.utcnow, onupdate=datetime.datetime.utcnow)

# ==========================================
# AUDIT, COMPLIANCE & GOVERNANCE SCHEMAS
# ==========================================
class DbAuditLog(Base):
    __tablename__ = "audit_logs"
    id = Column(String, primary_key=True, index=True)
    user_id = Column(String, nullable=True, index=True)
    action = Column(String, nullable=False, index=True)
    request_path = Column(String, nullable=False)
    method = Column(String, nullable=False)
    ip_address = Column(String, nullable=True)
    parameters_json = Column(JSON, nullable=True)
    tamper_proof_hash = Column(String, nullable=False) # Data integrity check hash
    timestamp = Column(DateTime, default=datetime.datetime.utcnow)

class DbUserActivityLog(Base):
    __tablename__ = "user_activity_logs"
    id = Column(String, primary_key=True, index=True)
    user_id = Column(String, nullable=False, index=True)
    activity_type = Column(String, nullable=False, index=True)
    description = Column(String, nullable=False)
    timestamp = Column(DateTime, default=datetime.datetime.utcnow)

class DbLoginHistory(Base):
    __tablename__ = "login_histories"
    id = Column(String, primary_key=True, index=True)
    user_id = Column(String, nullable=False, index=True)
    login_status = Column(String, default="SUCCESS") # SUCCESS, FAILED
    ip_address = Column(String, nullable=True)
    user_agent = Column(String, nullable=True)
    timestamp = Column(DateTime, default=datetime.datetime.utcnow)

class DbSecurityEvent(Base):
    __tablename__ = "security_events"
    id = Column(String, primary_key=True, index=True)
    event_type = Column(String, nullable=False, index=True)
    severity = Column(String, default="LOW") # LOW, MEDIUM, HIGH, CRITICAL
    description = Column(String, nullable=False)
    timestamp = Column(DateTime, default=datetime.datetime.utcnow)

class DbComplianceEvent(Base):
    __tablename__ = "compliance_events"
    id = Column(String, primary_key=True, index=True)
    compliance_rule = Column(String, nullable=False, index=True)
    status = Column(String, default="PASSED") # PASSED, FAILED
    details = Column(String, nullable=False)
    timestamp = Column(DateTime, default=datetime.datetime.utcnow)

class DbEntityHistory(Base):
    __tablename__ = "entity_histories"
    id = Column(String, primary_key=True, index=True)
    entity_type = Column(String, nullable=False, index=True)
    entity_id = Column(String, nullable=False, index=True)
    action = Column(String, nullable=False) # e.g. CREATE, UPDATE, DELETE
    before_state = Column(JSON, nullable=True)
    after_state = Column(JSON, nullable=True)
    modified_by = Column(String, nullable=False)
    timestamp = Column(DateTime, default=datetime.datetime.utcnow)

class DbConfigurationHistory(Base):
    __tablename__ = "configuration_histories"
    id = Column(String, primary_key=True, index=True)
    config_key = Column(String, nullable=False, index=True)
    before_value = Column(String, nullable=True)
    after_value = Column(String, nullable=True)
    modified_by = Column(String, nullable=False)
    timestamp = Column(DateTime, default=datetime.datetime.utcnow)

# ==========================================
# WORKFLOW & PROCESS AUTOMATION SCHEMAS
# ==========================================
class DbWorkflowInstance(Base):
    __tablename__ = "workflow_instances"
    id = Column(String, primary_key=True, index=True)
    workflow_name = Column(String, nullable=False, index=True) # e.g. "BUDGET_APPROVAL"
    current_step = Column(String, nullable=False)
    assignee_id = Column(String, nullable=True, index=True)
    status = Column(String, default="ACTIVE", index=True) # ACTIVE, COMPLETED, ESCALATED
    sla_due_date = Column(DateTime, nullable=True)
    escalation_count = Column(Integer, default=0)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

class DbWorkflowTask(Base):
    __tablename__ = "workflow_tasks"
    id = Column(String, primary_key=True, index=True)
    instance_id = Column(String, ForeignKey("workflow_instances.id", ondelete="CASCADE"), nullable=False)
    task_title = Column(String, nullable=False)
    status = Column(String, default="PENDING", index=True) # PENDING, APPROVED, REJECTED
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

# ==========================================
# SECURITY OPERATIONS CENTER (SOC) SCHEMAS
# ==========================================
class DbSecurityThreat(Base):
    __tablename__ = "security_threats"
    id = Column(String, primary_key=True, index=True)
    threat_type = Column(String, nullable=False, index=True) # e.g. BRUTE_FORCE, API_ABUSE, INTRUSION
    source_ip = Column(String, nullable=True)
    risk_score = Column(Float, default=50.0)
    status = Column(String, default="DETECTED", index=True) # DETECTED, MITIGATED, FALSE_POSITIVE
    timestamp = Column(DateTime, default=datetime.datetime.utcnow)

class DbSecurityIncident(Base):
    __tablename__ = "security_incidents"
    id = Column(String, primary_key=True, index=True)
    title = Column(String, nullable=False)
    description = Column(String, nullable=False)
    severity = Column(String, default="MEDIUM", index=True) # LOW, MEDIUM, HIGH, CRITICAL
    status = Column(String, default="OPEN", index=True) # OPEN, INVESTIGATING, RESOLVED
    assigned_to = Column(String, nullable=True)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
