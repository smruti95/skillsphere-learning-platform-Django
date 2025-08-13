# from kafka import KafkaProducer
# import json
# import threading

# class KafkaProducerSingleton:
#     _instance = None
#     _lock = threading.Lock()

#     def __new__(cls):
#         if cls._instance is None:
#             with cls._lock:
#                 if cls._instance is None:
#                     cls._instance = KafkaProducer(
#                         bootstrap_servers='localhost:9092',  
#                         value_serializer=lambda v: json.dumps(v).encode('utf-8'),
#                         linger_ms=10,
#                         retries=5
#                     )
#         return cls._instance

# producer = KafkaProducerSingleton()
# from kafka import KafkaProducer
# import json

# # Kafka broker URL, same as in docker-compose
# KAFKA_BROKER_URL = 'localhost:19092'  

# producer = KafkaProducer(
#     bootstrap_servers=KAFKA_BROKER_URL,
#     value_serializer=lambda v: json.dumps(v).encode('utf-8')
# )

# def publish_audit_log(data: dict):
#     """
#     Publish the audit log dictionary to Kafka topic 'audit-logs'
#     """
#     producer.send('audit-logs', value=data)
#     producer.flush()
import os
from kafka import KafkaProducer
import json

# Detect if running inside Docker (you can set this env var in docker-compose)
if os.getenv('DOCKER_ENV') == '1':
    KAFKA_BROKER_URL = 'kafka:9092'  
else:
    KAFKA_BROKER_URL = 'localhost:19092'  

producer = KafkaProducer(
    bootstrap_servers=KAFKA_BROKER_URL,
    value_serializer=lambda v: json.dumps(v).encode('utf-8'),
    api_version=(7, 4, 0),  
)

def publish_audit_log(data: dict):
    """
    Publish the audit log dictionary to Kafka topic 'audit-logs'
    """
    producer.send('audit-logs', value=data)
    producer.flush()
