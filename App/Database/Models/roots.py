from pydantic import BaseModel


class RootResponseModel(BaseModel):
    wapi: str
