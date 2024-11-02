import peewee, datetime
from Database.Models.base_model import BaseModel as dbBaseModel
from pydantic import BaseModel, constr
from uuid import uuid4, UUID
from typing import Optional
from datetime import datetime


class Payments(dbBaseModel):
    id = peewee.UUIDField(unique=True, default=uuid4)
    user_id = peewee.UUIDField()
    payment_type = peewee.CharField()  # debit, credit
    transaction_number = peewee.CharField(unique=True)
    description = peewee.TextField(null=True)
    multiplier = peewee.SmallIntegerField()  # 1, -1
    amount = peewee.FloatField()
    transaction_date = peewee.DateTimeField(default=datetime.now())
    status = peewee.SmallIntegerField(default=1)
    created_at = peewee.DateTimeField(default=datetime.now())
    updated_at = peewee.DateTimeField(default=datetime.now())


class PaymentCreateModel(BaseModel):
    user_id: UUID
    transaction_number: constr(min_length=1)
    description: Optional[constr(max_length=255)] = None
    payment_type: constr(min_length=5, max_length=6)
    multiplier: Optional[int] = None
    amount: float
    transaction_date: Optional[datetime] = None


class PaymentUpdateModel(BaseModel):
    transaction_number: Optional[constr(min_length=1)] = None
    description: Optional[constr(max_length=255)] = None
    payment_type: Optional[constr(min_length=5, max_length=6)] = None
    multiplier: Optional[int] = None
    amount: Optional[float] = None
    transaction_date: Optional[datetime] = None
    status: Optional[int] = None


class PaymentResponseModel(BaseModel):
    id: UUID
    user_id: UUID
    payment_type: str
    transaction_number: str  # utr
    description: Optional[str]
    multiplier: int
    amount: float
    transaction_date: datetime
    status: int
    created_at: datetime
    updated_at: datetime
