import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from dotenv import load_dotenv
import os
from utils.templates import generate_template

load_dotenv()

SMTP_SERVER = os.getenv("SMTP_SERVER")
SMTP_PORT = int(os.getenv("SMTP_PORT", 587))
SMTP_USERNAME = os.getenv("SMTP_USERNAME")
SMTP_PASSWORD = os.getenv("SMTP_PASSWORD")
SENDER_EMAIL = os.getenv("SENDER_EMAIL")

def send_bulk_mails(crew_data):
    sent = []
    for crew in crew_data:
        msg = MIMEMultipart("alternative")
        msg["From"] = SENDER_EMAIL
        msg["To"] = crew["email"]
        msg["Subject"] = f"Reminder: {crew['reminder_type']} Expiry"
        html_content = generate_template(crew["name"], crew["reminder_type"], crew["expiry_date"])
        msg.attach(MIMEText(html_content, "html"))

        try:
            with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
                server.starttls()
                server.login(SMTP_USERNAME, SMTP_PASSWORD)
                server.send_message(msg)
                sent.append(crew["email"])
        except Exception as e:
            print(f"Failed to send to {crew['email']}: {e}")
    return sent
