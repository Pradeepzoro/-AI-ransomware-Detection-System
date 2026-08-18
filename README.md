# 🤖 AI Ransomware Detection System

A proactive cybersecurity solution that leverages **Machine Learning and behavioral analysis** to detect potentially malicious ransomware activity in real time.

The system monitors **file-system activity, process behavior, and file entropy** to identify suspicious encryption patterns and generate a threat score for active processes.

---

## 🚀 Features

* 🤖 **Machine Learning Detection**
  Uses a trained ML model such as Random Forest to classify suspicious and legitimate system behavior.

* 🔍 **Behavioral Analysis**
  Analyzes process activity, file modifications, system behavior, and other indicators associated with ransomware.

* 📊 **Entropy Monitoring**
  Detects abnormal increases in file entropy that may indicate encrypted files.

* ⚠️ **Anomaly Detection**
  Identifies unusual patterns in process execution, file modifications, and resource usage.

* 🎯 **Real-Time Threat Scoring**
  Assigns a threat score to active processes based on observed behavior.

* 🚨 **Security Alerts**
  Generates notifications when potentially malicious ransomware behavior is detected.

* 🛑 **Threat Response**
  Provides the ability to isolate or quarantine suspicious processes when configured.

---

## 🧠 How It Works

The system follows a behavioral detection pipeline:

```text
System Activity
      │
      ▼
File & Process Monitoring
      │
      ▼
Feature Extraction
      │
      ├── File Modifications
      ├── File Entropy
      ├── Process Activity
      └── Resource Usage
      │
      ▼
Machine Learning Model
      │
      ▼
Threat Score
      │
   ┌──┴───┐
   ▼      ▼
Normal  Suspicious
          │
          ▼
      Security Alert
          │
          ▼
   Optional Quarantine
```

The detector continuously observes system behavior and extracts relevant features. These features are passed to the trained machine learning model, which evaluates whether the activity resembles legitimate behavior or ransomware-like activity.

---

## 📂 Project Structure

```text
AI-ransomware-Detection-System/
│
├── detector.py          # Main detection and ML inference engine
├── train_model.py       # Model training script
├── monitor.py           # File-system and process monitoring
├── alerts.py            # Security alert and notification system
│
├── dataset/
│   ├── benign/          # Legitimate behavioral samples
│   └── malicious/       # Ransomware behavioral samples
│
├── models/              # Trained ML models
├── logs/                # Detection and security logs
│
└── README.md            # Project documentation
```

---

## 🤖 Machine Learning

The system can use machine learning algorithms to identify ransomware behavior.

### Example Models

* Random Forest
* Logistic Regression
* Support Vector Machine (SVM)
* LSTM
* Isolation Forest

The training process uses behavioral features extracted from benign and malicious samples.

### Example Features

| Feature                | Description                           |
| ---------------------- | ------------------------------------- |
| File Modifications     | Number of files modified by a process |
| File Creation Rate     | Frequency of new file creation        |
| File Extension Changes | Changes to file extensions            |
| Entropy                | Measure of file randomness            |
| Process Activity       | Number of operations performed        |
| CPU Usage              | Process CPU utilization               |
| Memory Usage           | Process memory consumption            |

---

## 📊 Threat Scoring

The system generates a threat score based on the observed behavior.

```text
Threat Score: 0.00 ─────────────── 1.00

0.00 - 0.30  → Low Risk
0.31 - 0.70  → Suspicious
0.71 - 1.00  → High Risk
```

When the threat score exceeds the configured threshold, the system can generate an alert and optionally initiate a response action.

---

## 🛠️ Technologies Used

* **Python 3.10+**
* **Scikit-learn**
* **Pandas**
* **NumPy**
* **Psutil**
* **Machine Learning**
* **File-System Monitoring**
* **Behavioral Analysis**

---

## 📋 Prerequisites

Before running the project, make sure you have:

* Python **3.10 or later**
* Administrator/root privileges where required
* Required Python dependencies

Install the dependencies:

```bash
pip install scikit-learn pandas psutil numpy
```

---

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/Pradeepzoro/AI-ransomware-Detection-System.git
```

### 2. Navigate to the Project

```bash
cd AI-ransomware-Detection-System
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

If `requirements.txt` is not available:

```bash
pip install scikit-learn pandas psutil numpy
```

---

## ▶️ Usage

### Train the Model

```bash
python train_model.py
```

### Start the Monitor

```bash
python monitor.py
```

### Start the Detector

```bash
python detector.py
```

The system will monitor configured processes and file-system activity and generate alerts when suspicious behavior is detected.

---

## 🚨 Alerts

When potentially malicious behavior is identified, the alert system can provide information such as:

```text
⚠️ RANSOMWARE ACTIVITY DETECTED

Process: suspicious_process.exe
Threat Score: 0.87
Files Modified: 142
Entropy Increase: High

Recommended Action: Quarantine Process
```

---

## 🔐 Cybersecurity Concepts Demonstrated

This project provides practical experience with:

* Ransomware detection
* Behavioral threat detection
* Machine Learning for cybersecurity
* File-system monitoring
* Process monitoring
* Entropy-based analysis
* Anomaly detection
* Threat scoring
* Security alerts
* Automated incident response

---

## 🔮 Future Enhancements

* [ ] Deep learning-based behavioral detection
* [ ] Real-time dashboard
* [ ] Advanced process isolation
* [ ] YARA rule integration
* [ ] SIEM integration
* [ ] Email and Telegram security alerts
* [ ] Windows Event Log integration
* [ ] Automated incident response
* [ ] MITRE ATT&CK technique mapping
* [ ] Continuous model retraining
* [ ] Detection performance dashboard

---

## ⚠️ Disclaimer

This project is intended for **educational purposes and authorized cybersecurity research**.

The system should be tested only on systems and files for which you have permission. Do not use ransomware samples or intentionally malicious software on production systems.

---

## 👨‍💻 Author

**Pradeep S**

Cybersecurity enthusiast interested in **AI-based threat detection, network security, vulnerability assessment, and security automation**.

⭐ If you find this project useful, consider giving the repository a star!


Setup

Clone the repository:

git clone https://github.com/Pradeepzoro/AI-ransomware-Detection-System.git
