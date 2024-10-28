import peewee
from Database.Models.base_model import BaseModel as dbBaseModel
from pydantic import BaseModel, EmailStr, constr, conint, validator
from uuid import uuid4, UUID
from datetime import datetime
from typing import Optional
from Utils.password import hashPassword
import playhouse.postgres_ext


class Users(dbBaseModel):
    id = peewee.UUIDField(unique=True, default=uuid4)
    name = peewee.CharField()
    email = peewee.CharField(unique=True)
    country_code = peewee.SmallIntegerField()
    mobile_number = peewee.BigIntegerField()
    password = peewee.CharField()
    access_token = peewee.CharField(unique=True, null=True)
    token_expire_at = peewee.DateTimeField(null=True)
    fixed_price = playhouse.postgres_ext.BinaryJSONField(null=True)
    variable_price = playhouse.postgres_ext.BinaryJSONField(null=True)
    wallet = peewee.FloatField(default=0)
    credit_limit = peewee.BigIntegerField(default=0)
    type = peewee.CharField(default="user")
    status = peewee.SmallIntegerField(default=1)
    created_at = peewee.DateTimeField(default=datetime.now())
    updated_at = peewee.DateTimeField(default=datetime.now())


class PriceModel(BaseModel):
    price: float
    limit: int
    used: int


class PriceList(BaseModel):
    message: PriceModel


class UserCreateModel(BaseModel):
    name: constr(min_length=1, max_length=255)
    email: EmailStr
    password: constr(min_length=8, max_length=16)
    country_code: conint(gt=0, lt=300) = None
    mobile_number: conint(gt=999_999_999, lt=9_999_999_999) = None
    fixed_price: dict
    variable_price: dict
    credit_limit: int

    @validator("password")
    def hash_password(cls, password):
        return hashPassword(password)


class UserUpdateModel(BaseModel):
    name: Optional[constr(min_length=1, max_length=255)] = None
    password: Optional[constr(min_length=8, max_length=16)] = None
    country_code: Optional[conint(gt=0, lt=300)] = None
    mobile_number: Optional[conint(gt=999_999_999, lt=9_999_999_999)] = None
    fixed_price: Optional[PriceList] = None
    variable_price: Optional[PriceList] = None
    wallet: Optional[float] = None
    credit_limit: Optional[int] = None

    @validator("password")
    def hash_password(cls, password):
        return hashPassword(password)


class UserResponseModel(BaseModel):
    id: UUID
    name: str
    email: EmailStr
    country_code: int
    mobile_number: int
    access_token: Optional[str]
    token_expire_at: Optional[datetime]
    status: int
    created_at: datetime
    updated_at: datetime
