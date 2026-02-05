from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class UserBase(BaseModel):
    username: str
    email: str
    bio: Optional[str] = ''
    profile_picture: Optional[str] = ''

class UserCreate(UserBase):
    password: str

class UserResponse(UserBase):
    id: int
    created_at: datetime
    class Config:
        orm_mode = True

class PostBase(BaseModel):
    caption: Optional[str] = ''

class PostCreate(PostBase):
    image_url: str

class PostResponse(PostBase):
    id: int
    user_id: int
    image_url: str
    created_at: datetime
    class Config:
        orm_mode = True

class CommentBase(BaseModel):
    text: str

class CommentResponse(CommentBase):
    id: int
    user_id: int
    post_id: int
    created_at: datetime
    class Config:
        orm_mode = True
