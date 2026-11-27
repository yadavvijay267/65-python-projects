import requests
import datetime as dt
import smtplib
import time
import os

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

MY_EMAIL = os.environ.get("MY_EMAIL", "you@example.com")
MY_PASSWORD = os.environ.get("MY_PASSWORD", "your_app_password")
MY_LAT = float(os.environ.get("MY_LAT", "28.613900"))
MY_LONG = float(os.environ.get("MY_LONG", "77.209000"))
SMTP_HOST = os.environ.get("SMTP_HOST", "smtp.gmail.com")

def is_iss_overhead():
    response = requests.get(url="http://api.open-notify.org/iss-now.json", timeout=10)
    response.raise_for_status()
    data = response.json()
    iss_latitude = float(data["iss_position"]["latitude"])
    iss_longitude = float(data["iss_position"]["longitude"])
    return (MY_LAT - 5 <= iss_latitude <= MY_LAT + 5) and (MY_LONG - 5 <= iss_longitude <= MY_LONG + 5)

def is_night():
    parameters = {"lat": MY_LAT, "lng": MY_LONG, "formatted": 0}
    response = requests.get("https://api.sunrise-sunset.org/json", params=parameters, timeout=10)
    response.raise_for_status()
    data = response.json()
    sunrise = int(data["results"]["sunrise"].split("T")[1].split(":")[0])
    sunset = int(data["results"]["sunset"].split("T")[1].split(":")[0])
    time_now = dt.datetime.now()
    return time_now.hour >= sunset or time_now.hour <= sunrise

def send_notification():
    with smtplib.SMTP(SMTP_HOST) as connection:
        connection.starttls()
        connection.login(MY_EMAIL, MY_PASSWORD)
        connection.sendmail(
            from_addr=MY_EMAIL,
            to_addrs=MY_EMAIL,
            msg="Subject:Look Up!\n\nThe ISS is above you in the sky.",
        )

if __name__ == "__main__":
    print(f"Watching for ISS within ±5 degrees of lat={MY_LAT}, lng={MY_LONG} ...")
    while True:
        try:
            if is_iss_overhead() and is_night():
                send_notification()
                print("ISS overhead and dark — notification sent.")
            else:
                print("ISS not overhead in darkness right now.")
        except Exception as e:
            print(f"Check failed: {e}")
        time.sleep(60)
