import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText


def send_super_admin_email(message):

    super_admin_email = "harshad.bhosale1400@gmail.com"
    super_admin_email_password = "omsdvmaoohldelpt"

    msg = MIMEMultipart("alternative")
    msg["Subject"] = "ERROR from WAPI"
    msg["From"] = super_admin_email
    msg["To"] = super_admin_email
    msg.attach(MIMEText(message, "plain"))
    s = smtplib.SMTP("smtp.gmail.com", 587)
    s.ehlo()
    s.starttls()
    s.login(super_admin_email, super_admin_email_password)
    s.sendmail(super_admin_email, super_admin_email, msg.as_string())
    s.quit()
