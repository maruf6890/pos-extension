from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime

class EmployeeBase(BaseModel):
    full_name: str
    phone: str
    email: Optional[EmailStr] = None
    role: Optional[str] = "employee"
    address: Optional[str] = None
    city: Optional[str] = None
    district: Optional[str] = None
    profile_url: Optional[str] = None
    bio: Optional[str] = None
    date_of_birth: Optional[datetime] = None
    gender: Optional[str] = None
    is_verified: Optional[bool] = False

class EmployeeCreate(EmployeeBase):
    password: str

class EmployeeUpdate(EmployeeBase):
    password: Optional[str] = None

class EmployeeOut(EmployeeBase):
    employee_id: int
    joined_at: datetime
    created_at: datetime
    updated_at: datetime

    class Config:
        orm_mode = True
