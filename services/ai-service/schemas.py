from typing import Optional, List, Dict, Any
from pydantic import BaseModel

class ConversationCreate(BaseModel):
    title: str

class MessageSend(BaseModel):
    content: str
    language: Optional[str] = "en" # en, hi, mr, ta, te, kn, gu, pa, bn

class FeedbackCreate(BaseModel):
    messageId: str
    rating: float
    comments: Optional[str] = None

class SearchIndexCreate(BaseModel):
    title: str
    description: Optional[str] = None
    category: str
    sourceId: str
    metadataJson: Optional[Dict[str, Any]] = None

class RecommendationCreate(BaseModel):
    category: str
    recommendationText: str
    confidenceScore: float
    assumptionsJson: Optional[Dict[str, Any]] = None

# ==========================================
# DOCUMENT MANAGEMENT SCHEMAS
# ==========================================
class DocumentUpload(BaseModel):
    title: str
    content: str
    category: Optional[str] = "GENERAL"
    tags: Optional[List[str]] = None

class DocumentSignatureCreate(BaseModel):
    signatureHash: str

# ==========================================
# AI PLANNING & SCENARIO ANALYSIS SCHEMAS
# ==========================================
class PlanningScenarioCreate(BaseModel):
    title: str
    category: str # INFRASTRUCTURE, BUDGET, POPULATION, TRANSPORT, ENVIRONMENT
    assumptions: List[str]
    targetParameters: Dict[str, Any]
