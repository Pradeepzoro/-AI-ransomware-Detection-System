import os

LOG_FILE = "logs/ransomware_logs.txt"
REPORT_FILE = "logs/detection_report.txt"

def generate_report():
    if not os.path.exists(LOG_FILE):
        print(" Log file not found. Run dashboard first...!!")
        return

    total = 0
    alerts = 0

    with open(LOG_FILE, "r") as f:
        lines = f.readlines()
        total = len(lines)
        alerts = sum(1 for line in lines if "RANSOMWARE DETECTED" in line)

    with open(REPORT_FILE, "w") as r:
        r.write("AI-Based Ransomware Detection Report\n")
        r.write("----------------------------------\n")
        r.write(f"Total Monitoring Entries : {total}\n")
        r.write(f"Ransomware Alerts       : {alerts}\n")
        r.write(f"Normal Activities       : {total - alerts}\n")

    print("Report generated successfully.....")

if __name__ == "__main__":
    generate_report()
