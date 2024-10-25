from enum import Enum


class FILE_TYPE(Enum):
    IMAGE = "image"
    VIDEO = "video"


INCOME_TAX_ENDPOINT = "https://eportal.incometax.gov.in/iec/guestservicesapi"

HEADERS = {
    "Accept": "application/json, text/plain, */*",
    "Accept-Language": "en-GB,en;q=0.9",
    "Connection": "keep-alive",
    "Content-Type": "application/json",
    "Origin": "https://eportal.incometax.gov.in",
    "Referer": "https://eportal.incometax.gov.in/iec/foservices/",
    "Sec-Fetch-Dest": "empty",
    "Sec-Fetch-Mode": "cors",
    "Sec-Fetch-Site": "same-origin",
    "sec-ch-ua-mobile": "?0",
    "sn": "verifyYourPanService",
}


IMAGE_EXTENSIONS = [
    "png",
    "jpeg",
    "jpg",
    "heic",
    "heif",
    "heics",
    "svg",
]


VIDEO_EXTENSIONS = [
    "webm",
    "gif",
    "ogg",
    "mp4",
    "mpeg",
    "mov",
    "mkv",
]
