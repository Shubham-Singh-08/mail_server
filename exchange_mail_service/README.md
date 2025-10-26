# Exchange Mail Service (FastAPI)

## Overview
A FastAPI backend that connects to AIMS API, fetches crew data, and sends reminder emails via Microsoft Exchange SMTP.

## Setup
1. Create and activate virtual environment
2. Install dependencies: `pip install -r requirements.txt`
3. Configure `.env` with your credentials
4. Run server: `uvicorn main:app --reload`
5. Visit `http://127.0.0.1:8000/send-reminders`

## Files
- `main.py`: FastAPI entry
- `mail_service.py`: Handles email sending
- `aims_api.py`: Fetches crew data
- `utils/templates.py`: Email HTML templates
