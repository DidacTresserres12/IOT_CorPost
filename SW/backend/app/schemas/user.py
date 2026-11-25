from pydantic import BaseModel, EmailStr
from typing import Optional


# --- INPUT SCHEMAS (Request Bodies) ---

# PUT /users/me
class UserUpdateInput(BaseModel):
    """Schema for updating user profile. All fields optional."""
    username: str
    password: str
    consent: bool
    premium: bool


# --- OUTPUT SCHEMAS (Response Bodies) ---
   

#GET /me
class UserGetResponse(BaseModel):
    userid: str
    username: str
    email: str
    premium: bool
    consent: bool
    device_id: str

