import datetime as dt
import pandas
import random
import smtplib
import os

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

MY_EMAIL = os.environ.get("MY_EMAIL", "you@example.com")
MY_PASSWORD = os.environ.get("MY_PASSWORD", "your_app_password")
SMTP_HOST = os.environ.get("SMTP_HOST", "smtp.gmail.com")
SMTP_PORT = int(os.environ.get("SMTP_PORT", "587"))

today = dt.datetime.now()
today_tuple = (today.month, today.day)

data = pandas.read_csv("birthdays.csv")
birthdays_dict = {(row.month, row.day): row for (_, row) in data.iterrows()}

def send_birthday_wishes():
    if today_tuple not in birthdays_dict:
        print("No birthdays today.")
        return
    birthday_person = birthdays_dict[today_tuple]
    file_path = f"letter_templates/letter_{random.randint(1, 3)}.txt"
    with open(file_path) as letter_file:
        contents = letter_file.read()
        contents = contents.replace("[NAME]", birthday_person["name"])
    print(f"Sending birthday email to {birthday_person['name']}...")
    with smtplib.SMTP(SMTP_HOST, SMTP_PORT) as connection:
        connection.starttls()
        connection.login(MY_EMAIL, MY_PASSWORD)
        connection.sendmail(
            from_addr=MY_EMAIL,
            to_addrs=birthday_person["email"],
            msg=f"Subject:Happy Birthday!\n\n{contents}",
        )
    print("Email sent.")

if __name__ == "__main__":
    # Course version runs daily; weekday check example kept from the course:
    # weekday = today.weekday()  # Monday=0 ... Sunday=6
    send_birthday_wishes()
