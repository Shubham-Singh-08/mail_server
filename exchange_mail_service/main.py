from fastapi import FastAPI
from mail_service import send_bulk_mails
from aims_api import fetch_crew_data

app = FastAPI(title="Exchange Mail Service")

@app.get("/send-reminders")
def send_reminders():
    crew_data = fetch_crew_data()
    result = send_bulk_mails(crew_data)
    return {"status": "success", "details": result}
