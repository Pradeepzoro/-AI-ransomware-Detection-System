AI Ransomware Detection System

A proactive security solution that leverages Machine Learning to identify and block ransomware activities before they can encrypt sensitive data. This project focuses on behavioral analysis and file-system monitoring to distinguish between legitimate user activity and malicious encryption patterns.

🤖 Core AI Capabilities

Behavioral Analysis: Uses a trained [e.g., Random Forest / LSTM] model to analyze system calls and file modifications.

Entropy Monitoring: Detects sudden increases in file entropy, a common indicator of encryption.

Anomaly Detection: Identifies irregular patterns in process execution and resource usage.

Real-time Scoring: Provides a "Threat Score" for active processes to determine if they should be quarantined.

📂 Project Structure

FileDescription

detector.py

The main engine that monitors system activity and runs the AI inference.

train_model.py

Script used to train the detection model on ransomware datasets.

dataset/

Directory containing benign and malicious behavioral samples used for training.

monitor.py

Handles low-level file system hooks and event capturing.

alerts.py

Notification system for when a threat is detected.

🛠️ Installation

Prerequisites

Python 3.10+

Dependencies: scikit-learn, pandas, psutil, numpy

Privileges: Administrator/Sudo access for process monitoring.

Setup

Clone the repository:

git clone https://github.com/Pradeepzoro/AI-ransomware-Detection-System.git
