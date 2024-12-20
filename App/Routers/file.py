from fastapi import APIRouter, status, Depends, UploadFile, HTTPException
from fastapi.responses import FileResponse
from uuid import UUID, uuid4
import base64
from Helper.oauth2 import get_current_user
from Helper.constants import VIDEO_EXTENSIONS, IMAGE_EXTENSIONS


router = APIRouter(prefix="/files", tags=["File"])


@router.get(
    "/",
    status_code=status.HTTP_200_OK,
)
def allFiles():
    pass


@router.get(
    "/{id}",
    status_code=status.HTTP_200_OK,
)
def fetchFile(
    id: str,
    current_user: UUID = Depends(get_current_user),
):
    # check with FileResponse
    extension = id.split(".")[-1]

    if extension in IMAGE_EXTENSIONS:
        file_type = "image"
    elif extension in VIDEO_EXTENSIONS:
        file_type = "video"
    else:
        raise HTTPException(status_code=400, detail="Not supported file")

    with open(f"/files/{id}", "rb") as f:
        base64Content = base64.b64encode(f.read())

    return {
        "file": f"data:{file_type}/{extension};base64,{base64Content.decode("utf-8")}",
        "file_type": file_type,
    }


@router.post(
    "/",
    status_code=status.HTTP_201_CREATED,
)
def uploadFile(
    file: UploadFile,
    current_user: UUID = Depends(get_current_user),
):
    filename = uuid4()

    image_extension = None
    video_extension = None

    if "image" in file.content_type:
        image_extension = file.content_type.split("image/")[-1]
        file_type = "image"
    elif "video" in file.content_type:
        video_extension = file.content_type.split("video/")[-1]
        file_type = "video"
    else:
        raise HTTPException(status_code=400, detail="Not supported file")

    if image_extension and (image_extension not in IMAGE_EXTENSIONS):
        raise HTTPException(status_code=400, detail="Not a valid or supported Image")

    if video_extension and (video_extension not in VIDEO_EXTENSIONS):
        raise HTTPException(status_code=400, detail="Not a valid or supported Video")

    extension = image_extension or video_extension

    with open(f"/files/{filename}.{extension}", "wb") as f:
        f.write(file.file.read())

    return {"file": f"{filename}.{extension}", "file_type": file_type}
