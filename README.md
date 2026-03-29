# Hybrid Cloud Auto-Scaling System

## 📌 Overview

This project implements a hybrid cloud auto-scaling system where a local VM monitors resource usage and dynamically provisions or decommissions cloud resources on Google Cloud Platform.

## 🚀 Features

* Real-time CPU & Memory monitoring
* Dual-threshold auto-scaling (Hysteresis)
* Automatic VM provisioning (Scale Up)
* Automatic VM termination (Scale Down)
* Flask web app deployment

## ⚙️ Tech Stack

* Python (psutil, Flask)
* Bash scripting
* Google Cloud Platform (Compute Engine)
* VirtualBox (Ubuntu VM)

## 📊 Scaling Logic

* Scale Up: CPU/Memory > 75%
* Scale Down: CPU/Memory < 40%

## ▶️ How to Run

### 1. Install dependencies

pip3 install -r requirements.txt

### 2. Start monitoring

python3 monitor.py

### 3. Generate load (optional)

stress --cpu 2 --timeout 60

## 👨‍💻 Author

Aditya Nerlekar
