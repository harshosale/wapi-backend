import os
from Database.Models.api_calls import mark_api_call


def send_message(current_user, mobile, message, image=None, file=None, file_type=None):
    if file:
        command = f"npx mudslide@latest -c '/creds/{current_user.id}' send-file --type {file_type} {mobile} '{message}' {file} > send_output.txt"
    elif image:
        command = f"npx mudslide@latest -c '/creds/{current_user.id}' send-image --caption '{message}' {mobile} {image}  > send_output.txt"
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

    os.remove("send_output.txt")

    mark_api_call(
        current_user.id,
        "send_message",
        {
            "mobile": mobile,
            "message": message,
            "image": image,
            "file": file,
        },
        str(status_code),
    )

    return {"status_code": status_code, "message": message}
