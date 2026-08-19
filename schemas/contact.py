from pydantic import BaseModel, Field, EmailStr, HttpUrl
from datetime import datetime

# 一覧表示用モデル
class ContactList(BaseModel):
    id: int
    name: str = Field(..., min_length=2, max_length=50)
    created_at: datetime
    class Config: # ORMモデルと紐付け
        from_attributes = True

class ContactBase(BaseModel):
    name: str = Field(..., min_length=2, max_length=50)
    email: EmailStr
    url: HttpUrl | None = Field(default=None)
    gender: int = Field(..., strict=True, ge=0, le=2)
    message: str = Field(..., max_length=200)
    is_enabled: bool = Field(default=False)
    class Config:
        from_attributes = True

# 詳細表示用モデル
class ContactDetail(ContactBase):
    id: int
    created_at: datetime
    class Config:
        from_attributes = True

# 保存用モデル
class ContactCreate(ContactBase):
    pass