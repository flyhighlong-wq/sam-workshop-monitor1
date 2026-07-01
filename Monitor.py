import os
import requests
from bs4 import BeautifulSoup

URL = "https://www.singaporeartmuseum.sg/art-events/events/sam-art-carnival"
TARGET_TEXT = "Stay tuned for registration link"

# Fetch credentials securely from GitHub environment secrets
TELEGRAM_TOKEN = os.environ["TELEGRAM_TOKEN"]
TELEGRAM_CHAT_ID = os.environ["TELEGRAM_CHAT_ID"]

def send_telegram_alert(message):
    telegram_url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    payload = {"chat_id": TELEGRAM_CHAT_ID, "text": message, "parse_mode": "Markdown"}
    requests.post(telegram_url, json=payload)

def check_status():
    headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
    try:
        response = requests.get(URL, headers=headers)
        if response.status_code != 200:
            print(f"Failed to fetch page. Status code: {response.status_code}")
            return
            
        soup = BeautifulSoup(response.text, 'html.parser')
        
        if TARGET_TEXT not in soup.text:
            alert_msg = f"🚨 *SAM ART CARNIVAL ALERT!* 🚨\n\nThe text '{TARGET_TEXT}' is missing. Links might be LIVE!\n\nCheck here: {URL}"
            send_telegram_alert(alert_msg)
            print("Alert sent to Telegram!")
        else:
            print("Still waiting... Placeholder text is present.")
            
    except Exception as e:
        print(f"Error occurred: {e}")

if __name__ == "__main__":
    check_status()
  
