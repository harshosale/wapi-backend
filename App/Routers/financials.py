from fastapi import APIRouter, status, Depends, HTTPException
from Helper.oauth2 import get_current_user
from Database.Models.api_calls import ApiCalls
from Database.Models.users import Users
from Database.Models.payments import PaymentResponseModel, Payments, PaymentCreateModel
from uuid import UUID
import peewee

router = APIRouter(prefix="/financials", tags=["Financials"])


@router.post("/", status_code=status.HTTP_200_OK, response_model=PaymentResponseModel)
def makePayment(
    payment: PaymentCreateModel,
    current_user: UUID = Depends(get_current_user),
):
    if (
        Users.select()
        .where(Users.id == current_user.id, Users.type == "super_admin")
        .dicts()
        .get_or_none()
    ) is None:
        raise HTTPException(status_code=400, detail="Invalid Request")

    user = Users.select().where(Users.id == payment.user_id).dicts().get_or_none()

    if user is None:
        raise HTTPException(status_code=400, detail="Invalid User")

    if (
        Payments.select()
        .where(
            Payments.transaction_number == payment.transaction_number,
            Payments.user_id == payment.user_id,
        )
        .dicts()
        .get_or_none()
    ) is not None:
        raise HTTPException(status_code=400, detail="UTR already exists")

    if payment.payment_type not in ["debit", "credit"]:
        raise HTTPException(status_code=400, detail="Invalid payment type")

    payment.multiplier = -1 if payment.payment_type == "debit" else 1

    payment = Payments.create(**dict(payment))
    Users.update(wallet=user["wallet"] + payment.multiplier * payment.amount).where(
        Users.id == payment.user_id
    ).execute()

    return (
        Payments.select()
        .where(Payments.id == str(UUID(int=payment.id)), Payments.status == 1)
        .dicts()
        .get_or_none()
    )


@router.post("/rebalance", status_code=status.HTTP_200_OK)
def rebalance(
    current_user: UUID = Depends(get_current_user),
):
    if (
        Users.select()
        .where(Users.id == current_user.id, Users.type == "super_admin")
        .dicts()
        .get_or_none()
    ) is None:
        raise HTTPException(status_code=400, detail="Invalid Request")

    ApiCalls.delete().where(ApiCalls.status >= 400).execute()
    for user in Users.select():
        Users.update(
            wallet=(
                (
                    (
                        Payments.select(
                            peewee.fn.SUM(Payments.amount * Payments.multiplier)
                        )
                        .where(Payments.user_id == user.id, Payments.status == 1)
                        .dicts()
                        .get_or_none()
                    )["sum"]
                    or 0
                )
                - (
                    (
                        ApiCalls.select(peewee.fn.SUM(ApiCalls.cost))
                        .where(ApiCalls.user_id == user.id)
                        .dicts()
                        .get_or_none()
                    )["sum"]
                    or 0
                )
            )
        ).where(Users.id == user.id).execute()
