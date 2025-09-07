from weather_schema import Weather
from config import engine
from sqlalchemy import orm
import requests
import schedule
import time
import datetime
import logging
import os
from dotenv import load_dotenv

# Set up logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

# Load environment variables from .env file
load_dotenv()


def get_current_weather_data():
    request_id = os.getenv("OPEN_WEATHER_REQUEST_ID")
    appid = os.getenv("OPEN_WEATHER_APP_ID")
    response = requests.get(
        f"http://api.openweathermap.org/data/2.5/forecast?id={request_id}&appid={appid}")
    response = response.json()
    return response["list"]


def clean_data(data):
    clean_response = []
    for item in data:
        clean_response.append(
            {"temp": item["main"]["temp"],
             "pressure": item["main"]["pressure"],
             "humidity": item["main"]["humidity"],
             "max_temp": item["main"]["temp_max"],
             "min_temp": item["main"]["temp_min"],
             "wind_speed": item["wind"]["speed"],
             "description": item["weather"][0]["description"],
             "sea_level": item["main"]["sea_level"],
             "ground_level": item["main"]["grnd_level"],
             "feels_like": item["main"]["feels_like"],
             "date": item["dt_txt"].split(" ")[0]
             })

    return clean_response


def add_weather(weather_data):
    Session = orm.sessionmaker(bind=engine)
    session = Session()

    weathers = []
    for weather in weather_data:
        weathers.append(
            Weather(temp=weather["temp"],
                    pressure=weather["pressure"],
                    humidity=weather["humidity"],
                    max_temp=weather["max_temp"],
                    min_temp=weather["min_temp"],
                    wind_speed=weather["wind_speed"],
                    description=weather["description"],
                    sea_level=weather["sea_level"],
                    ground_level=weather["ground_level"],
                    feels_like=weather["feels_like"],
                    date=weather["date"]
                    )
        )
    try:
        # Create multiple user objects
        session.add_all(weathers)
        session.commit()
        print("Weathers added successfully.")

    except Exception as e:
        # This block runs if any database-related error occurs during the commit
        print(f"An error occurred: {e}")
        # IMPORTANT: Roll back the session to undo any changes
        session.rollback()
        print("Transaction rolled back.")

    finally:
        # This block always runs
        # It is crucial to close the session to release the database connection
        session.close()
        print("Session closed.")


def scheduled_task():
    """Task that runs every minute"""
    current_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    logging.info(f"📅 Scheduled task executed at {current_time}")

    # Your actual task logic here
    print(f"✅ Processing data at {current_time}")

    # Example: Check system status, process files, etc.
    # Replace this with your actual task
    process_data()


def process_data():
    resp = get_current_weather_data()
    clean_res = clean_data(resp)
    add_weather(clean_res)
    logging.info("Data processing completed")


def health_check():
    logging.info("❤️  Health check - system is running")


# Setup the schedule
schedule.every(1).minutes.do(scheduled_task)
schedule.every(10).minutes.do(health_check)  # Optional health check


def main():
    logging.info("🚀 Starting scheduled task runner (every minute)")
    logging.info("Press Ctrl+C to stop")

    # Run immediately once
    scheduled_task()

    try:
        while True:
            schedule.run_pending()
            time.sleep(1)  # Check every second if there's a task to run
    except KeyboardInterrupt:
        logging.info("⏹️  Script stopped by user")


if (__name__ == "__main__"):
    main()
