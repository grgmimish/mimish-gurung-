import csv
import os
from datetime import datetime

FILE_NAME = "bookings.csv"

def is_valid_date(date_text):
    try:
        datetime.strptime(date_text, "%Y-%m-%d")
        return True
    except ValueError:
        return False

def load_bookings():
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME, mode="r", newline="") as file:
        return list(csv.DictReader(file))

def book_appointment(name, date, time):
    if not name.strip():
        return "Error: Client name cannot be empty."
    if not is_valid_date(date):
        return "Error: Use YYYY-MM-DD format (e.g. 2026-12-12)."

    bookings = load_bookings()
    for row in bookings:
        if row["date"] == date and row["time"] == time:
            return f"Error: Slot {date} at {time} is already booked."

    file_exists = os.path.exists(FILE_NAME)
    with open(FILE_NAME, mode="a", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=["name", "date", "time"])
        if not file_exists:
            writer.writeheader()
        writer.writerow({"name": name.strip(), "date": date, "time": time})

    return f"Success: Booked {name.strip()} on {date} at {time}."

if __name__ == "__main__":
    print("=== Appointment Booking Tool ===")
    client = input("Client Name: ")
    appt_date = input("Date (YYYY-MM-DD): ")
    appt_time = input("Time (e.g. 10:00): ")
    print(book_appointment(client, appt_date, appt_time))