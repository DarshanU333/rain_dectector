import requests
import smtplib
import schedule
import time
from dotenv import load_dotenv
import os

load_dotenv()

# ---------------- CONFIGURATION ----------------

API_KEY = os.getenv("API_KEY")
CITY = os.getenv("CITY")

SENDER_EMAIL = os.getenv("SENDER_EMAIL")
APP_PASSWORD = os.getenv("APP_PASSWORD")

RECEIVER_EMAIL = os.getenv("RECEIVER_EMAIL")


# ------------------------------------------------


def umbrellaReminder():
    try:
        url = (
            f"https://api.openweathermap.org/data/2.5/weather"
            f"?q={CITY}&appid={API_KEY}&units=metric"
        )

        response = requests.get(url)
        data = response.json()

        if "weather" not in data:
            print("Error from API:", data.get("message", "Unknown error"))
            return

        weather = data["weather"][0]["main"]
        temperature = data["main"]["temp"]
        
        print(f"Weather: {weather}")
        print(f"Temperature: {temperature}°C")

        rainy_conditions = [
            "Rain",
            "Drizzle",
            "Thunderstorm",
            "Mist",
            "Fog"
        ]

        
        if weather in rainy_conditions:
            subject = "☔ Umbrella Reminder"

            body = (
                f"Hello,\n\n"
                f"Weather condition in {CITY}: {weather}\n"
                f"Temperature: {temperature}°C\n\n"
                f"Don't forget to carry an umbrella today!\n\n"
                f"Regards,\n"
                f"Weather Reminder Bot"
            )

        else:
            subject = "🌤 Weather Update"

            body = (
                f"Hello,\n\n"
                f"Weather condition in {CITY}: {weather}\n"
                f"Temperature: {temperature}°C\n\n"
                f"No rain is expected today. No umbrella needed.\n\n"
                f"Regards,\n"
                f"Weather Reminder Bot"
            )

        message = f"Subject: {subject}\n\n{body}"

        smtp = smtplib.SMTP("smtp.gmail.com", 587)
        smtp.starttls()
        smtp.login(SENDER_EMAIL, APP_PASSWORD)
        smtp.sendmail(
            SENDER_EMAIL,
            RECEIVER_EMAIL,
            message.encode('utf-8')
        )
        smtp.quit()
        print('Mail sent successfully !')

           
    except Exception as e:
        print("Error:", e)


# Run every day at 6:00 AM
schedule.every().day.at("06:00").do(umbrellaReminder)

print("Umbrella Reminder Started...")
umbrellaReminder()    #(just for checking porpose)

while True:
    schedule.run_pending()
    time.sleep(60)