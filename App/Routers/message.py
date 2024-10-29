from fastapi import APIRouter, status, Depends, HTTPException
from Database.Models.messages import MessageModel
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

    if template is None:
        raise HTTPException(status_code=400, detail="Template not Found")

    content = template["content"].replace("{{", "{").replace("}}", "}")
    params = list((template["params"] or {}).keys())

    file = template["file"]
    file_type = template["file_type"]

    if file:
        file = f"/files/{file}"

    response = None

    for param in message.params:
        if params:
            if not param.data:
                raise HTTPException(status_code=400, detail="Missing Param Values")
            for variable in params:
                if variable not in param.data:
                    raise HTTPException(status_code=400, detail="Missing Param Values")

        if params:
            formatted_message = content.format(**param.data)
        else:
            formatted_message = content

        response = send_message(
            current_user,
            param.phone,
            formatted_message,
            file=file,
            file_type=file_type,
        )

        if response and response["status_code"] != 200:
            raise HTTPException(
                status_code=response["status_code"], detail=response["message"]
            )

    return {"status_code": response["status_code"], "message": response["message"]}
