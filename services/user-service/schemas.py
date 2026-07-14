from typing import List, Optional
from pydantic import BaseModel

class PreferenceUpdate(BaseModel):
    highContrast: Optional[bool] = None
    fontSize: Optional[str] = None
    screenReaderOptimizations: Optional[bool] = None
    emailNotifications: Optional[bool] = None
    pushNotifications: Optional[bool] = None
    alertCategories: Optional[List[str]] = None
    shareLocation: Optional[bool] = None
    profileVisibility: Optional[str] = None

class CitizenProfileUpdate(BaseModel):
    phoneNumber: Optional[str] = None
    residentialArea: Optional[str] = None
    avatarUrl: Optional[str] = None

class GovProfileUpdate(BaseModel):
    agencyName: str
    departmentCode: str
    officeAddress: Optional[str] = None

class SavedProjectCreate(BaseModel):
    projectId: str
