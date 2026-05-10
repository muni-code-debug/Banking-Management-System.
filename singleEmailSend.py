from smtplib import SMTP
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import os
from dotenv import load_dotenv

load_dotenv()

SENDER_EMAIL = os.getenv("SENDER_EMAIL")
SENDER_PASSKEY = os.getenv("SENDER__PASSKEY")
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587

def SingleEmailSender(to_email:str, subject:str, body:str):
    
    msg = MIMEMultipart()
    msg['From'] = SENDER_EMAIL
    msg['To'] = to_email
    msg['Subject'] = subject
    msg.attach(MIMEText(body, 'plain'))
    with SMTP(SMTP_SERVER, SMTP_PORT) as smtp:
        smtp.starttls()
        smtp.login(SENDER_EMAIL, SENDER_PASSKEY)
        smtp.sendmail(SENDER_EMAIL, to_email, msg.as_string())
        print(f"Email sent successfully to {to_email}")