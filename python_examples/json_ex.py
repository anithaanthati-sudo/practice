
import json
api_response = '{"service": "user-auth", "replicas": 3, "status": "healthy"}'
service_info= json.loads(api_response)
print(f"Service {service_info['service']} has {service_info['replicas']} replicas and is {service_info['status']}")