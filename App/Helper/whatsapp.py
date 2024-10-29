import os
from Database.Models.api_calls import mark_api_call
from Database.Models.users import Users
from uuid import uuid4


def send_message(current_user, mobile, message, file=None, file_type=None):

    file_name = f"send_output_{uuid4()}.txt"

    if file_type == "image":
        command = f"""npx mudslide@latest -c "/creds/{current_user.id}" send-image --caption "{message}" {mobile} "{file}"  > {file_name} """
    elif file:
        command = f"""npx mudslide@latest -c "/creds/{current_user.id}" send-file --type "{file_type}" --caption "{message}" {mobile} "{file}" > {file_name} """
    else:
        command = f"""npx mudslide@latest -c "/creds/{current_user.id}" send {mobile} "{message}" > {file_name} """
    os.system(command)

    status_code = 500
    message = "Internal Server Error"
    response = ""

    with open(f"{file_name}", "r") as f:
        for line in f:
            if "success   Done" in line:
                status_code = 200
                message = "success"
                break
            if "Not logged in" in line:
                message = "Whatsapp Not logged in"
                status_code = 400
            response += str(line)

    if status_code == 500:
        print(
            ":::::::::::::::::\n:::::::::::::::::\n:::::::::::::::::\n:::::::::::::::::\n:::::::::::::::::\n:::::::::::::::::"
        )
        # notify_super_admin(response)
        print(response)
        print(
            ":::::::::::::::::\n:::::::::::::::::\n:::::::::::::::::\n:::::::::::::::::\n:::::::::::::::::\n:::::::::::::::::"
        )

    if os.path.exists(f"{file_name}"):
        os.remove(f"{file_name}")

    mark_api_call(
        current_user.id,
        "send_message",
        {
            parameter: value
            for parameter, value in {
                "mobile": mobile,
                "message": message,
                "file": file,
                "file_type": file_type,
            }.items()
            if value
        },
        str(status_code),
    )

    return {"status_code": status_code, "message": message}


# def notify_super_admin(message):
#     user = (
#         Users.select()
#         .where(Users.type == "super_admin", Users.status == 1)
#         .dicts()
#         .get_or_none()
#     )

#     command = f"""npx mudslide@latest -c "/creds/{user["id"]}" send {str(user["country_code"]) + str(user["mobile_number"])} "{message}" """

#     os.system(command)
