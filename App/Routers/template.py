from fastapi import APIRouter, status, Depends, HTTPException
from Database.Models.templates import (
    Templates,
    TemplateCreateModel,
    TemplateUpdateModel,
    TemplateResponseModel,
)
from uuid import UUID
from Helper.oauth2 import get_current_user
from typing import Optional
import uuid
import re

router = APIRouter(prefix="/templates", tags=["Templates"])


@router.get(
    "/",
    status_code=status.HTTP_200_OK,
    response_model=Optional[list[TemplateResponseModel]],
)
def listAllTemplates(current_user: UUID = Depends(get_current_user)):
    return list(
        Templates.select()
        .where(Templates.user_id == current_user.id)
        .order_by(Templates.status.desc(), Templates.updated_at.desc())
        .dicts()
    )


@router.get(
    "/{id}",
    status_code=status.HTTP_200_OK,
    response_model=Optional[TemplateResponseModel],
)
def getTemplate(id: UUID, current_user: UUID = Depends(get_current_user)):
    return (
        Templates.select()
        .where(
            Templates.id == id,
            Templates.user_id == current_user.id,
        )
        .dicts()
        .get_or_none()
    )


@router.post(
    "/", status_code=status.HTTP_201_CREATED, response_model=TemplateResponseModel
)
def createTemplate(
    template: TemplateCreateModel,
    current_user: UUID = Depends(get_current_user),
):
    if template.user_id is None:
        template.user_id = current_user.id

    if (
        Templates.select()
        .where(Templates.name == template.name, Templates.user_id == template.user_id)
        .dicts()
        .get_or_none()
    ) is not None:
        raise HTTPException(status_code=400, detail="Template Name already exists")

    variables = list(
        varibales.groups()[0]
        for varibales in re.finditer("{{([A-Za-z0-9_]+)}}", template.content)
    )

    if variables:
        if not template.params:
            raise HTTPException(status_code=400, detail="Content Params Missing")

        for variable in variables:
            if template.params.get(variable) is None:
                raise HTTPException(
                    status_code=400, detail="All Content Params Not Included"
                )

    template = Templates.create(**dict(template))

    return (
        Templates.select()
        .where(Templates.id == str(uuid.UUID(int=template.id)), Templates.status == 1)
        .dicts()
        .get_or_none()
    )


@router.put(
    "/{id}", status_code=status.HTTP_202_ACCEPTED, response_model=TemplateResponseModel
)
def updateTemplate(
    id: UUID,
    template: TemplateUpdateModel,
    current_user: UUID = Depends(get_current_user),
):

    if (
        template.name is not None
        and (
            Templates.select()
            .where(
                Templates.id != id,
                Templates.name == template.name,
                Templates.user_id == current_user.id,
            )
            .dicts()
            .get_or_none()
        )
        is not None
    ):
        raise HTTPException(status_code=400, detail="Template Name already exists")

    if template.content:
        variables = list(
            varibales.groups()[0]
            for varibales in re.finditer("{{([A-Za-z0-9_]+)}}", template.content)
        )

        if variables:
            if not template.params:
                raise HTTPException(status_code=400, detail="Content Params Missing")

            for variable in variables:
                if template.params.get(variable) is None:
                    raise HTTPException(
                        status_code=400, detail="All Content Params Not Included"
                    )

    Templates.update(template.dict(exclude_defaults=True)).where(
        Templates.id == id,
        Templates.status == 1,
        Templates.user_id == current_user.id,
    ).execute()

    return (
        Templates.select()
        .where(
            Templates.id == id,
            Templates.status == 1,
            Templates.user_id == current_user.id,
        )
        .dicts()
        .get_or_none()
    )


@router.put(
    "/{id}/mark-active",
    status_code=status.HTTP_202_ACCEPTED,
    response_model=TemplateResponseModel,
)
def updateTemplate(
    id: UUID,
    current_user: UUID = Depends(get_current_user),
):
    Templates.update(status=1).where(
        Templates.id == id,
        Templates.status == 0,
        Templates.user_id == current_user.id,
    ).execute()
    return (
        Templates.select()
        .where(
            Templates.id == id,
            Templates.status == 1,
            Templates.user_id == current_user.id,
        )
        .dicts()
        .get_or_none()
    )


@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def deleteTemplate(id: UUID, current_user: UUID = Depends(get_current_user)):
    Templates.update(status=0).where(
        Templates.id == id,
        Templates.status == 1,
        Templates.user_id == current_user.id,
    ).execute()
