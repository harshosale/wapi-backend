from pydantic import BaseModel, conint
from uuid import UUID
from typing import List, Union, Optional


class Message(BaseModel):
    phone: conint(gt=910_000_000_000, lt=919_999_999_999)
    message: str


class MessageModel(BaseModel):
    params: List[
        Union[conint(gt=910_000_000_000, lt=919_999_999_999), Message]
    ]  # india specific
    message: Optional[str] = None
    template: Optional[Union[UUID, str]] = None
