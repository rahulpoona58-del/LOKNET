import datetime
from sqlalchemy import Column, String, DateTime, ForeignKey, JSON, Float, Integer
from sqlalchemy.orm import declarative_base

Base = declarative_base()

class DbConversation(Base):
    __tablename__ = "conversations"
    id = Column(String, primary_key=True, index=True)
    user_id = Column(String, nullable=False, index=True)
    title = Column(String, nullable=False)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

class DbMessage(Base):
    __tablename__ = "messages"
    id = Column(String, primary_key=True, index=True)
    conversation_id = Column(String, ForeignKey("conversations.id", ondelete="CASCADE"), nullable=False)
    sender = Column(String, nullable=False) # USER or ASSISTANT
    content = Column(String, nullable=False)
    citations = Column(JSON, nullable=True) # List of source links
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

class DbDocument(Base):
    __tablename__ = "documents"
    id = Column(String, primary_key=True, index=True)
    title = Column(String, nullable=False)
    content = Column(String, nullable=False)
    source_url = Column(String, nullable=True)
    embedding = Column(JSON, nullable=True) # Simulated vector storage
    file_path = Column(String, nullable=True)
    category = Column(String, default="GENERAL", index=True)
    tags_json = Column(JSON, nullable=True)
    owner_id = Column(String, nullable=True, index=True)
    status = Column(String, default="DRAFT", index=True) # DRAFT, APPROVED, ARCHIVED
    version_number = Column(Integer, default=1)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

class DbDocumentVersion(Base):
    __tablename__ = "document_versions"
    id = Column(String, primary_key=True, index=True)
    document_id = Column(String, ForeignKey("documents.id", ondelete="CASCADE"), nullable=False)
    version_number = Column(Integer, nullable=False)
    file_path = Column(String, nullable=False)
    content = Column(String, nullable=False)
    created_by = Column(String, nullable=False)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

class DbDocumentSignature(Base):
    __tablename__ = "document_signatures"
    id = Column(String, primary_key=True, index=True)
    document_id = Column(String, ForeignKey("documents.id", ondelete="CASCADE"), nullable=False)
    signer_id = Column(String, nullable=False, index=True)
    signature_hash = Column(String, nullable=False)
    signed_at = Column(DateTime, default=datetime.datetime.utcnow)

class DbFeedback(Base):
    __tablename__ = "feedbacks"
    id = Column(String, primary_key=True, index=True)
    message_id = Column(String, ForeignKey("messages.id", ondelete="CASCADE"), nullable=False)
    rating = Column(Float, nullable=False) # 1.0 to 5.0
    comments = Column(String, nullable=True)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

class DbSearchIndexItem(Base):
    __tablename__ = "search_index_items"
    id = Column(String, primary_key=True, index=True)
    title = Column(String, nullable=False, index=True)
    description = Column(String, nullable=True)
    category = Column(String, nullable=False, index=True) # e.g. PROJECT, BUDGET, ANNOUNCEMENT, HOSPITAL, COMPLAINT
    source_id = Column(String, nullable=False)
    embedding = Column(JSON, nullable=True)
    metadata_json = Column(JSON, nullable=True)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

class DbUrbanRecommendation(Base):
    __tablename__ = "urban_recommendations"
    id = Column(String, primary_key=True, index=True)
    category = Column(String, nullable=False, index=True) # e.g. TRANSPORT, WATER, ENERGY, HEALTH
    recommendation_text = Column(String, nullable=False)
    confidence_score = Column(Float, default=0.90)
    assumptions_json = Column(JSON, nullable=True)
    status = Column(String, default="PROPOSED") # PROPOSED, APPROVED, DECLINED
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

# ==========================================
# AI PLANNING & SCENARIO ANALYSIS SCHEMAS
# ==========================================
class DbPlanningScenario(Base):
    __tablename__ = "planning_scenarios"
    id = Column(String, primary_key=True, index=True)
    title = Column(String, nullable=False)
    category = Column(String, nullable=False, index=True) # e.g. INFRASTRUCTURE, BUDGET, POPULATION, TRANSPORT, ENVIRONMENT
    assumptions_json = Column(JSON, nullable=True)
    target_parameters_json = Column(JSON, nullable=True)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

# ==========================================
# AI ORCHESTRATION PLATFORM MODELS
# ==========================================

class DbAIModel(Base):
    __tablename__ = "ai_models"
    id = Column(String, primary_key=True, index=True)
    name = Column(String, unique=True, nullable=False)
    version = Column(String, nullable=False)
    capability = Column(String, nullable=False) # e.g. VISION, LLM, TRANSLATION
    average_latency_ms = Column(Float, default=45.0)
    token_cost_per_million = Column(Float, default=0.5)

class DbAIPrompt(Base):
    __tablename__ = "ai_prompts"
    id = Column(String, primary_key=True, index=True)
    prompt_key = Column(String, unique=True, nullable=False)
    template = Column(String, nullable=False)
    version = Column(String, default="1.0.0")

class DbAIWorkflow(Base):
    __tablename__ = "ai_workflows"
    id = Column(String, primary_key=True, index=True)
    name = Column(String, unique=True, nullable=False)
    steps_json = Column(JSON, nullable=True) # Pipeline routing steps list

class DbAIUsageLog(Base):
    __tablename__ = "ai_usage_logs"
    id = Column(String, primary_key=True, index=True)
    model_id = Column(String, nullable=False, index=True)
    tokens_used = Column(Integer, default=0)
    cost = Column(Float, default=0.0)
    latency_ms = Column(Float, default=0.0)
    timestamp = Column(DateTime, default=datetime.datetime.utcnow)

