import datetime
from sqlalchemy import Column, String, Float, DateTime, ForeignKey, Integer, JSON, Boolean
from sqlalchemy.orm import declarative_base

Base = declarative_base()

class DbProject(Base):
    __tablename__ = "projects"
    id = Column(String, primary_key=True, index=True)
    title = Column(String, nullable=False)
    description = Column(String, nullable=False)
    status = Column(String, default="PROPOSED") # PROPOSED, TENDERED, ACTIVE, COMPLETED, DELAYED
    department_id = Column(String, nullable=False, index=True)
    current_progress_percent = Column(Integer, default=0)
    location_latitude = Column(Float, nullable=True)
    location_longitude = Column(Float, nullable=True)
    contractor_id = Column(String, ForeignKey("contractors.id", ondelete="SET NULL"), nullable=True)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.datetime.utcnow, onupdate=datetime.datetime.utcnow)

class DbProjectBudget(Base):
    __tablename__ = "project_budgets"
    project_id = Column(String, ForeignKey("projects.id", ondelete="CASCADE"), primary_key=True)
    allocated_amount = Column(Float, nullable=False)
    spent_amount = Column(Float, default=0.0)
    currency = Column(String, default="INR")
    financial_year = Column(String, nullable=False)

class DbProjectMilestone(Base):
    __tablename__ = "project_milestones"
    id = Column(String, primary_key=True, index=True)
    project_id = Column(String, ForeignKey("projects.id", ondelete="CASCADE"), nullable=False)
    title = Column(String, nullable=False)
    target_date = Column(DateTime, nullable=False)
    completed_date = Column(DateTime, nullable=True)
    status = Column(String, default="PENDING") # PENDING, IN_PROGRESS, COMPLETED

class DbContractor(Base):
    __tablename__ = "contractors"
    id = Column(String, primary_key=True, index=True)
    company_name = Column(String, unique=True, nullable=False)
    representative = Column(String, nullable=True)
    contact_email = Column(String, nullable=True)

# ==========================================
# BUDGET TRANSPARENCY MODULE SCHEMAS
# ==========================================
class DbBudgetAllocation(Base):
    __tablename__ = "budget_allocations"
    id = Column(String, primary_key=True, index=True)
    department_id = Column(String, nullable=False, index=True)
    allocated_amount = Column(Float, nullable=False)
    financial_year = Column(String, nullable=False)
    source = Column(String, nullable=False) # e.g. "Karnataka State Budget 2026-27"
    category = Column(String, nullable=False) # e.g. "INFRASTRUCTURE", "EDUCATION", "HEALTHCARE"

class DbFundRelease(Base):
    __tablename__ = "fund_releases"
    id = Column(String, primary_key=True, index=True)
    project_id = Column(String, ForeignKey("projects.id", ondelete="CASCADE"), nullable=False)
    amount_released = Column(Float, nullable=False)
    release_date = Column(DateTime, default=datetime.datetime.utcnow)
    released_by = Column(String, nullable=False)

class DbBudgetRevision(Base):
    __tablename__ = "budget_revisions"
    id = Column(String, primary_key=True, index=True)
    project_id = Column(String, ForeignKey("projects.id", ondelete="CASCADE"), nullable=False)
    original_amount = Column(Float, nullable=False)
    revised_amount = Column(Float, nullable=False)
    justification = Column(String, nullable=False)
    approved_date = Column(DateTime, default=datetime.datetime.utcnow)

class DbFinancialDocument(Base):
    __tablename__ = "financial_documents"
    id = Column(String, primary_key=True, index=True)
    title = Column(String, nullable=False)
    document_url = Column(String, nullable=False)
    document_type = Column(String, nullable=False) # e.g. "BUDGET_ORDER", "AUDIT_REPORT"
    uploaded_at = Column(DateTime, default=datetime.datetime.utcnow)

# ==========================================
# OPEN DATA MODULE SCHEMAS
# ==========================================
class DbDataset(Base):
    __tablename__ = "open_datasets"
    id = Column(String, primary_key=True, index=True)
    title = Column(String, nullable=False)
    description = Column(String, nullable=False)
    category = Column(String, nullable=False, index=True) # e.g. "TRANSPORT", "ENVIRONMENT", "BUDGETS"
    license_type = Column(String, default="CC-BY-4.0")
    source_agency = Column(String, nullable=False)
    is_published = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

class DbDatasetVersion(Base):
    __tablename__ = "open_dataset_versions"
    id = Column(String, primary_key=True, index=True)
    dataset_id = Column(String, ForeignKey("open_datasets.id", ondelete="CASCADE"), nullable=False)
    version_tag = Column(String, nullable=False) # e.g. "v1.0.0"
    file_url = Column(String, nullable=False)
    change_log = Column(String, nullable=True)
    released_at = Column(DateTime, default=datetime.datetime.utcnow)

class DbDatasetApiKey(Base):
    __tablename__ = "dataset_api_keys"
    id = Column(String, primary_key=True, index=True)
    user_id = Column(String, nullable=False, index=True)
    api_key_hash = Column(String, unique=True, nullable=False)
    tier = Column(String, default="STANDARD") # STANDARD, RESEARCHER, PREFERRED
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

class DbDatasetUsageLog(Base):
    __tablename__ = "dataset_usage_logs"
    id = Column(String, primary_key=True, index=True)
    api_key_id = Column(String, nullable=True, index=True)
    endpoint = Column(String, nullable=False)
    bytes_transferred = Column(Integer, default=0)
    accessed_at = Column(DateTime, default=datetime.datetime.utcnow)

# ==========================================
# TENDER & PROCUREMENT SCHEMAS
# ==========================================
class DbTender(Base):
    __tablename__ = "tenders"
    id = Column(String, primary_key=True, index=True)
    project_id = Column(String, ForeignKey("projects.id", ondelete="CASCADE"), nullable=False)
    title = Column(String, nullable=False)
    description = Column(String, nullable=False)
    budget_estimate = Column(Float, nullable=False)
    status = Column(String, default="OPEN", index=True) # OPEN, AWARDED, CANCELLED
    submission_deadline = Column(DateTime, nullable=False)
    awardee_id = Column(String, ForeignKey("contractors.id", ondelete="SET NULL"), nullable=True)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

class DbBid(Base):
    __tablename__ = "bids"
    id = Column(String, primary_key=True, index=True)
    tender_id = Column(String, ForeignKey("tenders.id", ondelete="CASCADE"), nullable=False)
    contractor_id = Column(String, ForeignKey("contractors.id", ondelete="CASCADE"), nullable=False)
    bid_amount = Column(Float, nullable=False)
    proposal_description = Column(String, nullable=False)
    status = Column(String, default="SUBMITTED", index=True) # SUBMITTED, WINNER, REJECTED
    submitted_at = Column(DateTime, default=datetime.datetime.utcnow)

# ==========================================
# INFRASTRUCTURE LIFECYCLE SCHEMAS
# ==========================================
class DbInfrastructureLifecycle(Base):
    __tablename__ = "infrastructure_lifecycles"
    id = Column(String, primary_key=True, index=True)
    project_id = Column(String, ForeignKey("projects.id", ondelete="CASCADE"), nullable=False)
    current_phase = Column(String, default="PLANNING", index=True) # PLANNING, DESIGN, CONSTRUCTION, OPERATION, MAINTENANCE, DECOMMISSIONED
    risk_level = Column(String, default="LOW") # LOW, MEDIUM, HIGH
    cost_efficiency_score = Column(Float, default=1.0) # 0 to 1
    updated_at = Column(DateTime, default=datetime.datetime.utcnow, onupdate=datetime.datetime.utcnow)

# ==========================================
# FINANCE & REVENUE SCHEMAS
# ==========================================
class DbRevenueCollection(Base):
    __tablename__ = "revenue_collections"
    id = Column(String, primary_key=True, index=True)
    department_id = Column(String, nullable=False, index=True)
    revenue_source = Column(String, nullable=False, index=True) # e.g. PROPERTY_TAX, LICENSE_FEE, PARKING_FEE
    amount_collected = Column(Float, nullable=False)
    collected_at = Column(DateTime, default=datetime.datetime.utcnow)

# ==========================================
# CONSTRUCTION MONITORING SCHEMAS
# ==========================================
class DbConstructionLog(Base):
    __tablename__ = "construction_logs"
    id = Column(String, primary_key=True, index=True)
    project_id = Column(String, ForeignKey("projects.id", ondelete="CASCADE"), nullable=False)
    progress_percent = Column(Integer, default=0)
    material_status_json = Column(JSON, nullable=True) # e.g. Cement levels, steel tons
    equipment_status_json = Column(JSON, nullable=True)
    drone_image_url = Column(String, nullable=True)
    logged_at = Column(DateTime, default=datetime.datetime.utcnow)

# ==========================================
# DIGITAL ECONOMY PLATFORM SCHEMAS
# ==========================================
class DbBusinessRegistry(Base):
    __tablename__ = "business_registries"
    id = Column(String, primary_key=True, index=True)
    business_name = Column(String, unique=True, nullable=False)
    category = Column(String, nullable=False, index=True) # e.g. STARTUP, MSME, LOCAL_MARKET
    owner_name = Column(String, nullable=False)
    annual_revenue = Column(Float, default=0.0)
    employee_count = Column(Integer, default=1)
    registered_at = Column(DateTime, default=datetime.datetime.utcnow)

class DbInvestmentLog(Base):
    __tablename__ = "investment_logs"
    id = Column(String, primary_key=True, index=True)
    investor_name = Column(String, nullable=False)
    amount_invested = Column(Float, nullable=False)
    target_entity_id = Column(String, ForeignKey("business_registries.id", ondelete="CASCADE"), nullable=False)
    timestamp = Column(DateTime, default=datetime.datetime.utcnow)

# ==========================================
# PUBLIC TRUST, PROCUREMENT, SCHEMES & CITIZEN SERVICES MODELS
# ==========================================

class DbOfficialAnnouncement(Base):
    __tablename__ = "official_announcements"
    id = Column(String, primary_key=True, index=True)
    title = Column(String, nullable=False)
    content = Column(String, nullable=False)
    source_agency = Column(String, nullable=False)
    published_date = Column(DateTime, default=datetime.datetime.utcnow)
    source_url = Column(String, nullable=True)

class DbPublicFeedback(Base):
    __tablename__ = "public_feedback"
    id = Column(String, primary_key=True, index=True)
    entity_type = Column(String, nullable=False) # PROJECT, BUDGET, DEPARTMENT, SCHEME, SERVICE
    entity_id = Column(String, nullable=False)
    user_id = Column(String, nullable=False)
    comment = Column(String, nullable=False)
    rating = Column(Integer, default=5)
    submitted_at = Column(DateTime, default=datetime.datetime.utcnow)

class DbGovernmentScheme(Base):
    __tablename__ = "government_schemes"
    id = Column(String, primary_key=True, index=True)
    title = Column(String, nullable=False)
    description = Column(String, nullable=False)
    department_id = Column(String, nullable=False, index=True)
    eligibility_criteria_json = Column(JSON, nullable=True)
    required_documents_json = Column(JSON, nullable=True)
    timeline_steps_json = Column(JSON, nullable=True)

class DbSchemeApplication(Base):
    __tablename__ = "scheme_applications"
    id = Column(String, primary_key=True, index=True)
    scheme_id = Column(String, ForeignKey("government_schemes.id", ondelete="CASCADE"), nullable=False)
    user_id = Column(String, nullable=False, index=True)
    status = Column(String, default="SUBMITTED") # SUBMITTED, UNDER_REVIEW, APPROVED, REJECTED
    applied_at = Column(DateTime, default=datetime.datetime.utcnow)

class DbCitizenService(Base):
    __tablename__ = "citizen_services"
    id = Column(String, primary_key=True, index=True)
    name = Column(String, nullable=False)
    description = Column(String, nullable=False)
    department_id = Column(String, nullable=False, index=True)
    processing_time_estimate = Column(String, nullable=True)

class DbServiceApplication(Base):
    __tablename__ = "service_applications"
    id = Column(String, primary_key=True, index=True)
    service_id = Column(String, ForeignKey("citizen_services.id", ondelete="CASCADE"), nullable=False)
    user_id = Column(String, nullable=False, index=True)
    status = Column(String, default="SUBMITTED") # SUBMITTED, IN_PROGRESS, APPROVED, REJECTED
    applied_at = Column(DateTime, default=datetime.datetime.utcnow)
    tracking_number = Column(String, unique=True, nullable=False)

class DbServiceAppointment(Base):
    __tablename__ = "service_appointments"
    id = Column(String, primary_key=True, index=True)
    service_id = Column(String, ForeignKey("citizen_services.id", ondelete="CASCADE"), nullable=False)
    user_id = Column(String, nullable=False, index=True)
    appointment_time = Column(DateTime, nullable=False)
    status = Column(String, default="BOOKED") # BOOKED, COMPLETED, CANCELLED

class DbInteroperabilityLog(Base):
    __tablename__ = "interoperability_logs"
    id = Column(String, primary_key=True, index=True)
    source_system = Column(String, nullable=False)
    target_system = Column(String, nullable=False)
    api_endpoint = Column(String, nullable=False)
    payload_size_bytes = Column(Integer, default=0)
    status = Column(String, default="SUCCESS")
    timestamp = Column(DateTime, default=datetime.datetime.utcnow)

class DbEventBusRule(Base):
    __tablename__ = "event_bus_rules"
    id = Column(String, primary_key=True, index=True)
    name = Column(String, nullable=False)
    trigger_type = Column(String, nullable=False) # e.g. TEMPERATURE_SURGE, SOS_ALERT
    target_action = Column(String, nullable=False) # e.g. CALL_WATER_VALVE, SMS_NOTIFY
    is_active = Column(Integer, default=1)

class DbEventLog(Base):
    __tablename__ = "event_logs"
    id = Column(String, primary_key=True, index=True)
    event_type = Column(String, nullable=False)
    payload_json = Column(JSON, nullable=True)
    status = Column(String, default="COMPLETED") # COMPLETED, RETRY, DLQ
    timestamp = Column(DateTime, default=datetime.datetime.utcnow)

class DbNationalCityRegistry(Base):
    __tablename__ = "national_cities"
    id = Column(String, primary_key=True, index=True)
    city_name = Column(String, unique=True, nullable=False)
    state = Column(String, nullable=False, index=True)
    population_count = Column(Integer, default=500000)
    infrastructure_index_rating = Column(Float, default=80.0)
    air_quality_score = Column(Float, default=110.0)



