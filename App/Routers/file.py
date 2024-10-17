from fastapi import APIRouter, status, Depends, UploadFile, HTTPException
from fastapi.responses import FileResponse
from uuid import UUID, uuid4
import base64
from Helper.oauth2 import get_current_user


router = APIRouter(prefix="/files", tags=["File"])


@router.get(
    "/{id}",
    status_code=status.HTTP_200_OK,
)
def uploadFile(
    id: str,
    current_user: UUID = Depends(get_current_user),
):
    with open(f"/files/{id}", "rb") as f:
        base64image = base64.b64encode(f.read())
    return f"data:image/{id.split('.')[-1]};base64,{base64image.decode("utf-8")}"


@router.post(
    "/",
    status_code=status.HTTP_201_CREATED,
)
def uploadFile(
    file: UploadFile,
    current_user: UUID = Depends(get_current_user),
):
    filename = uuid4()
    extension = file.content_type.split("image/")[-1]

    if extension not in [
        "png",
        "jpeg",
        "jpg",
        "heic",
        "heif",
        "heics",
        "svg"
    ]:
        raise HTTPException(status_code=400, detail="Not a valid Image")

    with open(f"/files/{filename}.{extension}", "wb") as f:
        f.write(file.file.read())

    return {"filename": f"{filename}.{extension}"}
