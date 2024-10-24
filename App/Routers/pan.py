from fastapi import APIRouter, HTTPException
from Database.Models.pans import PANRequestModel
from fastapi import APIRouter, status
import requests
from Helper.constants import INCOME_TAX_ENDPOINT, HEADERS

router = APIRouter(prefix="/pans", tags=["PAN"])


@router.post("/", status_code=status.HTTP_201_CREATED)
def createRequest(panReq: PANRequestModel):
    url = "/saveEntity/"
    data = panReq.dict(exclude_none=True, exclude={"otp", "reqId"})

    response = requests.post(
        url=f"{INCOME_TAX_ENDPOINT}{url}",
        json=data,
        headers=HEADERS,
        allow_redirects=False,
    )
    status_code = 400
    print(response.status_code)
    if response.status_code == 200:
        status_code = 200
    # {'header': {'formName': None}, 'messages': [], 'errors': [], 'reqId': 'FOS005914401095','subStatus': 'false', 'mobNo': '9130103785', 'otp': 'GENERATED'}

    data = response.json() or {}
    print(data)

    return {
        "status_code": status_code,
        "data": {
            "reqId": data.get("reqId", None),
        },
        "errors": "".join(data.get("errors", [])),
    }


@router.post("/verify", status_code=status.HTTP_201_CREATED)
def createRequest(panReq: PANRequestModel):

    url = "/validateOTP/"
    data = panReq.dict(exclude_none=True)
    if not (data.get("reqId") and data.get("otp")):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid Request ID or OTP"
        )

    response = requests.post(
        url=f"{INCOME_TAX_ENDPOINT}{url}",
        json=data,
        headers=HEADERS,
        allow_redirects=False,
    )
    if response.status_code != 200:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid Request ID or OTP"
        )
    # {'header': {'formName': None}, 'messages': [{'code': 'EF00015', 'type': 'REMARK', 'desc': 'OTP VALIDATED.', 'fieldName': None}, {'code': 'EF00002', 'type': 'INFO', 'desc': 'PAN is Active and details are as per PAN.', 'fieldName': None}], 'errors': [], 'reqId': 'FOS005914604093', 'panNumber': 'EALPB2823R', 'userid': 'PAN', 'status': 'P', 'dob': '2000-12-14 00:00:00.0', 'areaCd': 'PNE', 'aoNo': '5', 'dtPanGen': 1535913000000, 'fullName': 'HARSHAD ASHOK BHOSALE', 'subStatus': 'true', 'mobNo': '9130103785', 'otp': 'GENERATED'}
    data = response.json() or {}
    print(data)

    return {
        "status_code": response.status_code,
        "data": {
            "reqId": data.get("reqId", None),
        },
        "errors": "".join(data.get("errors", [])),
    }
