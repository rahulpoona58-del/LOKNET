from typing import Optional, List, Dict, Any
from pydantic import BaseModel

class ComplaintCreate(BaseModel):
    title: str
    description: str
    category: str
    latitude: float
    longitude: float
    evidences: Optional[List[Any]] = []

class StatusUpdate(BaseModel):
    status: str
    notes: Optional[str] = None
    assignedDepartment: Optional[str] = None

# ==========================================
# CITIZEN PARTICIPATION SCHEMAS
# ==========================================
class SuggestionCreate(BaseModel):
    title: str
    content: str
    category: Optional[str] = "GENERAL"

class PollCreate(BaseModel):
    title: str
    options: List[str]

class PollVote(BaseModel):
    option: str

# ==========================================
# PUBLIC SURVEYS & VOTING SCHEMAS
# ==========================================
class SurveyCreate(BaseModel):
    title: str
    scope: str
    questions: List[Dict[str, Any]]

class SurveyResponseSubmit(BaseModel):
    responses: List[Dict[str, Any]]
    citizenId: Optional[str] = None
