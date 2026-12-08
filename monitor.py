
import time
import urllib.request
import urllib.error
from datetime import datetime
from pathlib import Path

APP_URL = "http://localhost:8081"
CHECK_INTERVAL = 30

LOG_DIR = Path("logs")
LOG_DIR.mkdir(exist_ok=True)

LOG_FILE = LOG_DIR / "health.log"


def check_application():
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    try:
        request = urllib.request.Request(
            APP_URL,
            method="GET"
        )

        with urllib.request.urlopen(request, timeout=5) as response:
            if response.status == 200:
                status = "UP"
                message = f"HTTP {response.status}"
            else:
                status = "DOWN"
                message = f"HTTP {response.status}"

    except Exception as error:
        status = "DOWN"
        message = str(error)

    log_entry = f"{timestamp} | {status} | {message}"

    print(log_entry)

    with open(LOG_FILE, "a", encoding="utf-8") as file:
        file.write(log_entry + "\n")


if __name__ == "__main__":
    print("Student Management System - Continuous Monitoring")
    print(f"Monitoring URL: {APP_URL}")
    print(f"Check interval: {CHECK_INTERVAL} seconds")
    print("Press Ctrl+C to stop monitoring.\n")

    try:
        while True:
            check_application()
            time.sleep(CHECK_INTERVAL)

    except KeyboardInterrupt:
        print("\nMonitoring stopped.")
