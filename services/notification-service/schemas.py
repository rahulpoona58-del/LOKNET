from typing import Dict, Optional
from pydantic import BaseModel

class TemplateCreate(BaseModel):
    name: str
    subject_template: str
    body_template: str
    locale: Optional[str] = "en"

class NotificationSend(BaseModel):
    userId: str
    channel: str # EMAIL, SMS, PUSH, IN_APP, TELEGRAM
    templateName: str
    variables: Dict[str, str]
