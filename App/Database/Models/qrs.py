import peewee
from Database.Models.base_model import BaseModel as dbBaseModel
from pydantic import BaseModel, constr
from uuid import uuid4, UUID
from datetime import datetime
from typing import Optional


class QRs(dbBaseModel):
    id = peewee.UUIDField(unique=True, default=uuid4)
    user_id = peewee.UUIDField()
    content = peewee.TextField()
    logged = peewee.SmallIntegerField(default=0)
    status = peewee.SmallIntegerField(default=1)
    created_at = peewee.DateTimeField(default=datetime.now())
    updated_at = peewee.DateTimeField(default=datetime.now())


class QRCreateModel(BaseModel):
    user_id: Optional[UUID] = None
    content: str
    logged: int = 0


class QRUpdateModel(BaseModel):
    user_id: Optional[UUID] = None
    content: Optional[str] = None
    logged: Optional[int] = None


class QRResponseModel(BaseModel):
    id: UUID
    user_id: UUID
    content: str
    logged: int
    status: int
    created_at: datetime
    updated_at: datetime
