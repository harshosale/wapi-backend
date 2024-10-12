import peewee
from Database.Models.base_model import BaseModel as dbBaseModel
from pydantic import BaseModel, constr
from uuid import uuid4, UUID
from datetime import datetime
from typing import Optional


class Templates(dbBaseModel):
    id = peewee.UUIDField(unique=True, default=uuid4)
    user_id = peewee.UUIDField()
    name = peewee.CharField()
    content = peewee.TextField()
    status = peewee.SmallIntegerField(default=1)
    created_at = peewee.DateTimeField(default=datetime.now())
    updated_at = peewee.DateTimeField(default=datetime.now())


class TemplateCreateModel(BaseModel):
    user_id: Optional[UUID] = None
    name: constr(min_length=1, max_length=255)
    content: constr(min_length=1)


class TemplateUpdateModel(BaseModel):
    name: Optional[constr(min_length=1, max_length=255)] = None
    content: Optional[constr(min_length=1)] = None


class TemplateResponseModel(BaseModel):
    id: UUID
    user_id: UUID
    name: str
    content: str
    status: int
    created_at: datetime
    updated_at: datetime
