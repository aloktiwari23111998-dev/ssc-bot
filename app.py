import requests
import json
import os

BOT_TOKEN = "8317813854:AAHoYUumvS_1aXW_mo3z3VXa64TucPHhukw"
CHAT_ID = "-1002498251262"

API_URL = "https://ssc.gov.in/api/general-website/portal/records?page=1&limit=10&contentType=browse-exam&key=createdAt&order=DESC&isPaginationRequired=false&isAttachment=true&language=english&attributes=id,headline,examId,contentType,startDate,endDate,language,createdAt"

SEEN_FILE = "seen_ids.json"

# Load old IDs
if os.path.exists(SEEN_FILE):
    with open(SEEN_FILE, "r") as f:
        seen_ids = set(json.load(f))
else:
    seen_ids = set()

def save_ids():
    with open(SEEN_FILE, "w") as f:
        json.dump(list(seen_ids), f)

def send_telegram(title):
    message = f"""🚨 SSC LATEST UPDATE 💥

{title}

Join 👉 @SSC_DIARY 👈"""

    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    data = {"chat_id": CHAT_ID, "text": message}
    requests.post(url, data=data)

def check_updates():
    global seen_ids

    response = requests.get(API_URL)
    data = response.json()

    for item in data["data"]:
        title = item.get("headline")
        unique_id = str(item.get("id"))

        if unique_id not in seen_ids:
            seen_ids.add(unique_id)
            send_telegram(title)

    save_ids()

check_updates()
