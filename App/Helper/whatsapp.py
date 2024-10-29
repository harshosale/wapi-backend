import os
from Database.Models.api_calls import mark_api_call


def send_message(current_user, mobile, message, file=None, file_type=None):
    if file_type == "image":
        command = f"npx mudslide@latest -c '/creds/{current_user.id}' send-image --caption '{message}' {mobile} '{file}'  > send_output.txt"
    elif file:
        command = f"npx mudslide@latest -c '/creds/{current_user.id}' send-file --type '{file_type}' --caption '{message}' {mobile} '{file}' > send_output.txt"
    else:
        command = f"npx mudslide@latest -c '/creds/{current_user.id}' send {mobile} '{message}' > send_output.txt"
    os.system(command)

    status_code = 500
    message = "Internal Server Error"

    with open("send_output.txt", "r") as f:
        for line in f:
            if "success   Done" in line:
                status_code = 200
                message = "success"
                break
            if "Not logged in" in line:
                message = "Whatsapp Not logged in"
                status_code = 400

    if os.path.exists("send_output.txt"):
        os.remove("send_output.txt")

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
