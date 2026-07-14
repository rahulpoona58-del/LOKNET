from typing import Optional, List, Dict, Any
from pydantic import BaseModel

class ProjectCreate(BaseModel):
    title: str
    description: str
    departmentId: str
    latitude: Optional[float] = None
    longitude: Optional[float] = None

class MilestoneUpdate(BaseModel):
    title: str
    targetDate: str
    status: Optional[str] = "PENDING"

class BudgetUpdate(BaseModel):
    allocatedAmount: float
    spentAmount: float
    financialYear: str

class AllocationCreate(BaseModel):
    departmentId: str
    allocatedAmount: float
    financialYear: str
    source: str
    category: str

class FundReleaseCreate(BaseModel):
    amountReleased: float
    releasedBy: str

class RevisionCreate(BaseModel):
    originalAmount: float
    revisedAmount: float
    justification: str

# ==========================================
# OPEN DATA SCHEMAS
# ==========================================
class DatasetCreate(BaseModel):
    title: str
    description: str
    category: str
    sourceAgency: str
    licenseType: Optional[str] = "CC-BY-4.0"

class DatasetVersionCreate(BaseModel):
    versionTag: str
    fileUrl: str
    changeLog: Optional[str] = None

class ApiKeyRequest(BaseModel):
    userId: str
    tier: Optional[str] = "STANDARD"

# ==========================================
# TENDER & PROCUREMENT SCHEMAS
# ==========================================
class TenderCreate(BaseModel):
    projectId: str
    title: str
    description: str
    budgetEstimate: float
    submissionDeadline: str

class BidSubmit(BaseModel):
    contractorId: str
    bidAmount: float
    proposalDescription: str

# ==========================================
# INFRASTRUCTURE LIFECYCLE SCHEMAS
# ==========================================
class LifecycleCreate(BaseModel):
    projectId: str
    currentPhase: Optional[str] = "PLANNING"
    riskLevel: Optional[str] = "LOW"

class LifecycleTransition(BaseModel):
    phase: str
    riskLevel: Optional[str] = "LOW"

# ==========================================
# FINANCE & REVENUE SCHEMAS
# ==========================================
class RevenueCollect(BaseModel):
    departmentId: str
    revenueSource: str # e.g. PROPERTY_TAX, LICENSE_FEE, PARKING_FEE
    amountCollected: float

# ==========================================
# CONSTRUCTION MONITORING SCHEMAS
# ==========================================
class ConstructionLogCreate(BaseModel):
    progressPercent: int
    materialStatusJson: Optional[Dict[str, Any]] = None
    equipmentStatusJson: Optional[Dict[str, Any]] = None
    droneImageUrl: Optional[str] = None

# ==========================================
# DIGITAL ECONOMY SCHEMAS
# ==========================================
class BusinessRegistryCreate(BaseModel):
    businessName: str
    category: str # STARTUP, MSME, LOCAL_MARKET
    ownerName: str
    annualRevenue: float
    employeeCount: int

class InvestmentLogCreate(BaseModel):
    investorName: str
    amountInvested: float
    targetEntityId: str
