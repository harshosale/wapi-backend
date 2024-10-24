from pydantic import BaseModel, conint, Field, validator
from datetime import date
from typing import Optional
import base64


class PANRequestModel(BaseModel):
    panNumber: str = Field(pattern=r"^[A-Z]{5}[0-9]{4}[A-Z]{1}")
    fullName: str
    dob: date
    mobNo: conint(gt=1_000_000_000, lt=9_999_999_999)
    otp: Optional[conint(gt=100_000, lt=999_999)] = None
    reqId: Optional[str] = None
    areaCd: str = Field("91")
    serviceName: str = Field("verifyYourPanService")
    formName: str = Field("FO-009-VYPAN")

    @validator("fullName")
    def encodeFullName(cls, fullName):
        return base64.b64encode(fullName.encode("utf-8")).decode("utf-8")

    @validator("dob")
    def formatDOB(cls, dob):
        return dob.strftime("%Y-%m-%d")

    @validator("mobNo")
    def formatMobileNumber(cls, mobNo):
        return str(mobNo)

    @validator("otp")
    def formatOtp(cls, otp):
        return str(otp)
