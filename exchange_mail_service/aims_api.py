import requests
import os
from dotenv import load_dotenv

load_dotenv()

AIMS_API_URL = os.getenv("AIMS_API_URL")
AIMS_USERNAME = os.getenv("AIMS_USERNAME")
AIMS_PASSWORD = os.getenv("AIMS_PASSWORD")

def fetch_crew_data():
    response = requests.get(AIMS_API_URL, auth=(AIMS_USERNAME, AIMS_PASSWORD))
    if response.status_code == 200:
        data = response.json()
        # Filter logic example
        return [
            {
                "name": c.get("name"),
                "email": c.get("email"),
                "reminder_type": "passport",
                "expiry_date": c.get("passport_expiry")
            }
            for c in data if c.get("passport_expiry")
        ]
    else:
        raise Exception(f"Failed to fetch data: {response.status_code}")
