import os
from Database.Models.qrs import QRs, QRCreateModel


def generate_qr(user_id):
    pre_cleanup()
    os.system(f"timeout 60s sh ../login.sh '{user_id}'")


def logout_qr(user_id):
    pre_cleanup()
    os.system(f"""npx mudslide@latest -c "/creds/{user_id}" logout""")


def build_qr_from_login(user_id):
    if os.path.exists("../tmp/login.txt"):
        with open("../tmp/qr_code.txt", "w") as b:
            content = ""
            logged = 0
            with open("../tmp/login.txt", "r") as f:
                for i in f.readlines()[-1 - 30 : -1]:
                    if "Logged in" in i or 'use "logout" command first' in i:
                        logged = 1

                    b.write(str(i))
                    content += str(i)
            update_data = {"logged": logged} if logged else {"content": content}
            updated = (
                QRs.update(**update_data)
                .where(QRs.user_id == user_id, QRs.status == 1)
                .execute()
            )
            if updated == 0:
                QRs.create(
                    **dict(
                        QRCreateModel(user_id=user_id, content=content, logged=logged)
                    )
                )
        if logged:
            pre_cleanup()


def pre_cleanup():
    if os.path.exists("../tmp/login.txt"):
        os.remove("../tmp/login.txt")
    if os.path.exists("../tmp/qr_code.txt"):
        os.remove("../tmp/qr_code.txt")
