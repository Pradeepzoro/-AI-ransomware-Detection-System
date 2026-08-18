import streamlit as st
import time
import joblib

from monitor import get_cpu_usage
from file_monitor import start_file_monitor, get_file_change_count, get_recent_files
from entropy_check import calculate_entropy
from logger import log_event   


model = joblib.load("model.pkl")


folder_to_watch = "test_folder"
observer = start_file_monitor(folder_to_watch)


st.set_page_config(page_title="AI Ransomware Detection", layout="centered")
st.title("AI-Based Ransomware Detection System")
st.write("Real-time behavior-based ransomware detection dashboard")

cpu_placeholder = st.empty()
file_placeholder = st.empty()
entropy_placeholder = st.empty()
status_placeholder = st.empty()

try:
    while True:
        cpu = get_cpu_usage()
        file_changes = get_file_change_count()
        recent_files = get_recent_files()

       
        high_entropy = False
        for file in recent_files:
            try:
                if calculate_entropy(file) > 7.5:
                    high_entropy = True
            except:
                pass

       
        prediction = model.predict([[cpu]])

        cpu_placeholder.metric("CPU Usage (%)", cpu)
        file_placeholder.metric("File Changes", file_changes)
        entropy_placeholder.metric("High Entropy Detected", str(high_entropy))

    
        if prediction[0] == 40 or file_changes > 10 or high_entropy:
            status = "RANSOMWARE DETECTED"
            status_placeholder.error("RANSOMWARE ACTIVITY DETECTED!")
        else:
            status = "NORMAL"
            status_placeholder.success("SYSTEM NORMAL")

        
        log_event(cpu, file_changes, high_entropy, status)

        time.sleep(3)

except KeyboardInterrupt:
    observer.stop()
    observer.join()
