from pydantic import BaseModel, conint, constr
from uuid import UUID
from typing import List, Union, Optional


class Message(BaseModel):
    phone: conint(gt=910_000_000_000, lt=919_999_999_999)
    data: Optional[dict] = None


class MessageModel(BaseModel):
    params: List[Message]
    template: Union[UUID, constr(min_length=1)]
