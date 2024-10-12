from fastapi import APIRouter, status, Depends

from Database.Models.messages import MessageModel, Message
from Database.Models.templates import Templates
from Helper.whatsapp import send_message
from uuid import UUID
from Helper.oauth2 import get_current_user
from apscheduler.schedulers.background import BackgroundScheduler

scheduler = BackgroundScheduler()


router = APIRouter(prefix="/messages", tags=["Messages"])


@router.post(
    "/",
    status_code=status.HTTP_200_OK,
)
def sendMessage(
    message: MessageModel,
    current_user: UUID = Depends(get_current_user),
):
    params = {}

    if message.template:
        if type(message.template) == UUID:
            template = (
                Templates.select()
                .where(
                    Templates.user_id == current_user.id,
                    Templates.status == 1,
                    Templates.id == message.template,
                )
                .dicts()
                .get()
            )
        else:
            template = (
                Templates.select()
                .where(
                    Templates.user_id == current_user.id,
                    Templates.status == 1,
                    Templates.name == message.template,
                )
                .dicts()
                .get()
            )

        params["message"] = template["content"]
    for param in message.params:
        if type(param) == int:
            if message.message:
                send_message(current_user, param, message.message)
            else:
                if params["message"] is None:
                    raise "No message or Template passed"
                send_message(current_user, param, params["message"])

        if type(param) == Message:
            send_message(current_user, param.phone, param.message)

    return {"message": "success"}
