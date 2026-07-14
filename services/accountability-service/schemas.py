from typing import Dict, Optional, List, Any
from pydantic import BaseModel

class AnnouncementCreate(BaseModel):
    title: str
    departmentId: str
    sourceUrl: str
    details: str

class ManifestoCreate(BaseModel):
    politicalParty: str
    pledgeTitle: str
    details: str
    measurableMetrics: Optional[Dict[str, str]] = {}

class CommitmentCreate(BaseModel):
    title: str
    responsibleDepartment: str
    allocatedBudget: Optional[float] = None
    targetCompletionDate: Optional[str] = None

class AuditLogCreate(BaseModel):
    userId: Optional[str] = None
    action: str
    requestPath: str
    method: str
    ipAddress: Optional[str] = None
    parameters: Optional[Dict[str, Any]] = None

class SecurityEventCreate(BaseModel):
    eventType: str
    severity: str
    description: str

class ComplianceEventCreate(BaseModel):
    complianceRule: str
    status: str
    details: str

# ==========================================
# WORKFLOW & AUTOMATION SCHEMAS
# ==========================================
class WorkflowInstanceCreate(BaseModel):
    workflowName: str
    assigneeId: str
    slaMinutes: int

class WorkflowTaskAction(BaseModel):
    status: str # APPROVED, REJECTED

# ==========================================
# SECURITY OPERATIONS CENTER (SOC) SCHEMAS
# ==========================================
class SecurityThreatCreate(BaseModel):
    threatType: str
    sourceIp: Optional[str] = None
    riskScore: float

class SecurityIncidentCreate(BaseModel):
    title: str
    description: str
    severity: str
