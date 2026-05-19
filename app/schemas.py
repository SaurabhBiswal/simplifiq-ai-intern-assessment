from pydantic import BaseModel, EmailStr, HttpUrl
from typing import Optional

class LeadCreate(BaseModel):
    name: str
    email: EmailStr
    company_name: str
    company_website: HttpUrl
    comments: Optional[str] = None
