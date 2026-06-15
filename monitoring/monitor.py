import psutil
import time
import json

THRESHOLDS = {
    "cpu": 80.0,
    "memory": 90.0
}

while True:
    cpu = psutil.cpu_percent(interval=1)
    mem = psutil.virtual_memory().percent
    alerts = []
    if cpu > THRESHOLDS["cpu"]:
        alerts.append(f"CPU usage high: {cpu}%")
    if mem > THRESHOLDS["memory"]:
        alerts.append(f"Memory usage high: {mem}%")
    if alerts:
        print(json.dumps({"alerts": alerts}))
    time.sleep(5)
