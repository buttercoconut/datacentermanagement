# Configuration for the backend service
# In a real deployment, use environment variables or a .env file
DATABASE_URL = 'postgresql://user:password@localhost:5432/datacenter'
KAFKA_BROKER_URL = 'kafka://localhost:9092'
ALERT_THRESHOLD = {
    'cpu': 80.0,
    'memory': 90.0,
    'disk': 95.0
}
