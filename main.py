import requests
import time

TOKEN = "8208608157:AAG1bcDmZ1DTWweLV-emjTdl8F0fDSMIrHQ"
CHAT_ID = "879841397"

THRESHOLD = 999999

def send(msg):
    requests.get(
        f"https://api.telegram.org/bot{TOKEN}/sendMessage",
        params={"chat_id": CHAT_ID, "text": msg}
    )

def check():
    url = "https://api.skypicker.com/flights"

    params = {
        "fly_from": "BUD",
        "fly_to": "LAS",
        "date_from": "01/01/2027",
        "date_to": "28/02/2027",
        "curr": "HUF",
        "limit": 5,
        "sort": "price"
    }

    r = requests.get(url, params=params)
    data = r.json()

    if data.get("data"):
        best = data["data"][0]
        price = best["price"]
        link = best["deep_link"]

        send(f"TESZT\n{price} Ft\n{link}")

while True:
    check()
    time.sleep(60)
