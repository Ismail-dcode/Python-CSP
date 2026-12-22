
import psutil
import os
from datetime import datetime

def monitor_system():

    # Create reports directory
    os.makedirs("system_reports", exist_ok=True)

    # Generate unique filename
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    filename = f"system_reports/system_report_{timestamp}.txt"

    # Get RAM information
    memory = psutil.virtual_memory()

    # Get disk information
    disk_path = "C:\\" if os.name == "nt" else "/"
    disk = psutil.disk_usage(disk_path)

    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    report = f"""
==================================================
          SYSTEM RESOURCE MONITOR
==================================================

Time: {current_time}

--- MEMORY / RAM USAGE ---
Total     : {memory.total / (1024**3):.2f} GB
Used      : {memory.used / (1024**3):.2f} GB
Available : {memory.available / (1024**3):.2f} GB
Usage     : {memory.percent}%

--- DISK USAGE ---
Drive     : {disk_path}
Total     : {disk.total / (1024**3):.2f} GB
Used      : {disk.used / (1024**3):.2f} GB
Free      : {disk.free / (1024**3):.2f} GB
Usage     : {disk.percent}%

==================================================
"""

    # Display report
    print(report)

    # Save report
    with open(filename, "w") as file:
        file.write(report)

    print(f"Report successfully saved: {filename}")

if __name__ == "__main__":
    monitor_system()
