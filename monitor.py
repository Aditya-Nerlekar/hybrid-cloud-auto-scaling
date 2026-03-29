import psutil
import time
import os
from datetime import datetime

THRESHOLD_UP = 75
THRESHOLD_DOWN = 40

instance_running = False
LOG_FILE = "logs/monitor.log"


def log(message):
    with open(LOG_FILE, "a") as f:
        f.write(f"[{datetime.now()}] {message}\n")
    print(message)


def get_usage():
    cpu = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory().percent
    return cpu, memory


def trigger_scale_up():
    global instance_running
    if not instance_running:
        log("🚀 Scaling UP triggered")
        os.system("bash scale_up.sh")
        instance_running = True


def trigger_scale_down():
    global instance_running
    if instance_running:
        log("🧹 Scaling DOWN triggered")
        os.system("bash scale_down.sh")
        instance_running = False


def monitor():
    log("🔍 Monitoring started...")

    while True:
        cpu, memory = get_usage()
        log(f"CPU: {cpu}% | Memory: {memory}%")

        if cpu > THRESHOLD_UP or memory > THRESHOLD_UP:
            trigger_scale_up()

        elif cpu < THRESHOLD_DOWN and memory < THRESHOLD_DOWN:
            trigger_scale_down()

        time.sleep(5)


if __name__ == "__main__":
    monitor()