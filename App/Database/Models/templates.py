import peewee
from Database.Models.base_model import BaseModel as dbBaseModel
from pydantic import BaseModel, constr
from uuid import uuid4, UUID
from datetime import datetime
from typing import Optional
import playhouse.postgres_ext


class Templates(dbBaseModel):
    id = peewee.UUIDField(unique=True, default=uuid4)
    user_id = peewee.UUIDField()
    name = peewee.CharField()
    content = peewee.TextField()
    params = playhouse.postgres_ext.BinaryJSONField(null=True)
    file = peewee.CharField(null=True)
    file_type = peewee.CharField(null=True)
    status = peewee.SmallIntegerField(default=1)
    created_at = peewee.DateTimeField(default=datetime.now())
    updated_at = peewee.DateTimeField(default=datetime.now())


class TemplateCreateModel(BaseModel):
    user_id: Optional[UUID] = None
    name: constr(min_length=1, max_length=255)
    content: constr(min_length=1)
    params: Optional[dict] = None
    file: Optional[str] = None
    file_type: Optional[str] = None


class TemplateUpdateModel(BaseModel):
    name: Optional[constr(min_length=1, max_length=255)] = None
    content: Optional[constr(min_length=1)] = None
    params: Optional[dict] = None
    file: Optional[str] = None
    file_type: Optional[str] = None


class TemplateResponseModel(BaseModel):
    id: UUID
    user_id: UUID
    name: str
    content: str
    params: Optional[dict] = None
    file: Optional[str] = None
    file_type: Optional[str] = None
    status: int
    created_at: datetime
    updated_at: datetime
