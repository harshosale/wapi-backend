from Database.Models.base_model import BaseModel
from Database.database import database
from Database.Models.users import Users, UserCreateModel, PriceList, PriceModel
import os


def create_not_existence_tables():
    for table in BaseModel.__subclasses__():
        if not database.table_exists(table.__name__):
            table.create_table()


def create_super_admin():
    if not Users.get_or_none(type="super_admin"):
        Users.create(
            **dict(
                UserCreateModel(
                    name="harshosale",
                    email="harshad.bhosale1400@gmail.com",
                    password="12345678",
                    country_code=91,
                    mobile_number=9381714974,
                    fixed_price=PriceList(
                        message=PriceModel(price=0.4, limit=100000, used=0)
                    ).dict(),
                    variable_price=PriceList(
                        message=PriceModel(price=0.4, limit=100000, used=0)
                    ).dict(),
                    credit_limit=100,
                )
            ),
            type="super_admin"
        )

    if not os.path.exists("/creds"):
        os.mkdir("/creds")

    if not os.path.exists("/files"):
        os.mkdir("/files")
