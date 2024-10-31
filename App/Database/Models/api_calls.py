import peewee
from Database.Models.base_model import BaseModel as dbBaseModel
from Database.Models.users import Users
from pydantic import BaseModel, constr
from uuid import uuid4, UUID
from datetime import datetime
from typing import Optional
import json

import playhouse.postgres_ext


class ApiCalls(dbBaseModel):
    id = peewee.UUIDField(unique=True, default=uuid4)
    user_id = peewee.UUIDField()
    name = peewee.CharField()
    params = playhouse.postgres_ext.BinaryJSONField(null=True)
    cost = peewee.FloatField()
    status = peewee.CharField(default="200")
    created_at = peewee.DateTimeField(default=datetime.now())
    updated_at = peewee.DateTimeField(default=datetime.now())


class ApiCallCreateModel(BaseModel):
    user_id: UUID
    name: constr(min_length=1, max_length=255)
    params: Optional[dict] = None
    cost: float
    status: Optional[str] = None


def mark_api_call(user_id, name, params, status):
    if status[0] in ["2", "3"]:
        user = (
            Users.select().where(Users.id == user_id, Users.status == 1).dicts().get()
        )

        if (
            user["fixed_price"]["message"]["used"]
            == user["fixed_price"]["message"]["limit"]
        ):
            cost = user["variable_price"]["message"]["price"]
            user["wallet"] -= user["variable_price"]["message"]["price"]
            user["variable_price"]["message"]["used"] += 1
        else:
            cost = user["fixed_price"]["message"]["price"]
            user["wallet"] -= user["fixed_price"]["message"]["price"]
            user["fixed_price"]["message"]["used"] += 1
            user["fixed_price"]["message"]["limit"] = user["fixed_price"]["message"][
                "used"
            ]

        if (user["wallet"] + user["credit_limit"]) < 0:
            # if not user["type"] == "super_admin":

            # send alert
            pass

        ApiCalls.create(
            **dict(
                ApiCallCreateModel(
                    user_id=user_id, name=name, params=params, status=status, cost=cost
                )
            )
        )

        Users.update(
            fixed_price=user["fixed_price"],
            variable_price=user["variable_price"],
            wallet=user["wallet"],
        ).where(Users.id == user["id"], Users.status == user["status"]).execute()
