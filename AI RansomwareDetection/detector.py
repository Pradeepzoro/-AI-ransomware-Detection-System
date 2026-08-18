import time
import joblib
from monitor import get_cpu_usage
from file_monitor import start_file_monitor, get_file_change_count, get_recent_files
from entropy_check import calculate_entropy
from logger import log_event
model = joblib.load("model.pkl")

folder_to_watch = "test_folder"
observer = start_file_monitor(folder_to_watch)

print("AI-Based Real-Time Ransomware Detection Started...\n")

try:
    while True:
        cpu = get_cpu_usage()
        file_changes = get_file_change_count()
        recent_files = get_recent_files()

        high_entropy_detected = False

        for file in recent_files:
            try:
                entropy = calculate_entropy(file)
                if entropy > 7.5:
                    high_entropy_detected = True
            except:
                pass

        prediction = model.predict([[cpu]])

        if prediction[0] == 40 or file_changes > 10 or high_entropy_detected:
            print("ALERT! Possible Ransomware Detected")
            print(f"CPU: {cpu}% | File Changes: {file_changes} | High Entropy: {high_entropy_detected}")
        else:
            print(f"Normal | CPU: {cpu}% | File Changes: {file_changes}")

        time.sleep(3)

except KeyboardInterrupt:
    observer.stop()
    observer.join()

