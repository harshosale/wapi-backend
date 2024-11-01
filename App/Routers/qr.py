from fastapi import APIRouter, status, Depends, BackgroundTasks
from Database.Models.qrs import (
    QRs,
    QRResponseModel,
)
from uuid import UUID
from Helper.oauth2 import get_current_user
from Helper.qr import generate_qr, build_qr_from_login, logout_qr
from apscheduler.schedulers.background import BackgroundScheduler
from typing import Optional
import os

scheduler = BackgroundScheduler()


router = APIRouter(prefix="/qrs", tags=["QRs"])


@router.get(
    "/", status_code=status.HTTP_200_OK, response_model=Optional[QRResponseModel]
)
def getQR(
    current_user: UUID = Depends(get_current_user),
):

    return (
        QRs.select()
        .where(QRs.user_id == current_user.id, QRs.status == 1)
        .dicts()
        .get_or_none()
    )


@router.post(
    "/",
    status_code=status.HTTP_201_CREATED,
)
def generateQR(
    background_tasks: BackgroundTasks,
    current_user: UUID = Depends(get_current_user),
):
    background_tasks.add_task(generate_qr, str(current_user.id))
    try:
        scheduler.remove_job("my_qr_id")
    except:
        pass
    finally:
        scheduler.add_job(
            lambda: build_qr_from_login(str(current_user.id)),
            "interval",
            seconds=2,
            id="my_qr_id",
        )
        if scheduler.state == 0:
            scheduler.start()
    return {"message": "success"}


@router.delete(
    "/",
    status_code=status.HTTP_204_NO_CONTENT,
)
def logOutQR(
    current_user: UUID = Depends(get_current_user),
):
    user_id = str(current_user.id)
    logout_qr(user_id)

    if os.path.exists(f"/creds/{user_id}"):
        os.removedirs(f"/creds/{user_id}")

    QRs.delete().where(QRs.user_id == user_id).execute()
