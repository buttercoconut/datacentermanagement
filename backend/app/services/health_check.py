# Core logic for health check and alerting
from typing import Dict
from datetime import datetime
import smtplib
from email.message import EmailMessage

from ..config import ALERT_THRESHOLD
from ..models.server import Server

# Simulated alert function (would send to Kafka/Slack in prod)
def send_alert(server: Server, metrics: Dict[str, float]):
    msg = EmailMessage()
    msg['Subject'] = f'Alert: Server {server.id} exceeded threshold'
    msg['From'] = 'alert@datacenter.com'
    msg['To'] = 'admin@datacenter.com'
    body = f"Server {server.id} ({server.ip_address}) has high usage:\n"
    for k, v in metrics.items():
        body += f"  {k.upper()}: {v}%\n"
    msg.set_content(body)
    # For demo, just print instead of sending
    print('Sending alert:', body)


def check_server_health(server: Server) -> Dict[str, bool]:
    alerts: Dict[str, bool] = {}
    if server.cpu_usage > ALERT_THRESHOLD['cpu']:
        alerts['cpu'] = True
    if server.memory_usage > ALERT_THRESHOLD['memory']:
        alerts['memory'] = True
    if server.disk_usage > ALERT_THRESHOLD['disk']:
        alerts['disk'] = True
    if any(alerts.values()):
        send_alert(server, alerts)
    return alerts
