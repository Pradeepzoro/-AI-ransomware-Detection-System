from datetime import datetime
import os

LOG_DIR = "logs"
LOG_FILE = os.path.join(LOG_DIR, "ransomware_logs.txt")
os.makedirs(LOG_DIR, exist_ok=True)

def log_event(cpu, file_changes, entropy_flag, status):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    log_line = (
        f"[{timestamp}] "
        f"CPU={cpu}% | "
        f"Files={file_changes} | "
        f"HighEntropy={entropy_flag} | "
        f"Status={status}\n"
    )

    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(log_line)
