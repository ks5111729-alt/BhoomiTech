
import csv
import os
from datetime import datetime

HISTORY_FILE = "farmer_history.csv"


def save_history(activity, details):

    file_exists = os.path.exists(HISTORY_FILE)

    with open(HISTORY_FILE, "a", newline="", encoding="utf-8") as file:

        writer = csv.writer(file)

        if not file_exists:
            writer.writerow([
                "Date",
                "Time",
                "Activity",
                "Details"
            ])

        now = datetime.now()

        writer.writerow([
            now.strftime("%d-%m-%Y"),
            now.strftime("%I:%M:%S %p"),
            activity,
            details
        ])


def get_history():

    if not os.path.exists(HISTORY_FILE):
        return []

    with open(HISTORY_FILE, "r", encoding="utf-8") as file:

        reader = csv.DictReader(file)
        records = list(reader)

    return records[::-1]
