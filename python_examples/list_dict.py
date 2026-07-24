pods = [
    {"name": "auth-service", "CPU" : 45},
    {"name": "payment-service","CPU":92},
    {"name": "checkin-service","CPU":15}
]
for s in pods:
    if s["CPU"] > 80 :
        print(f"ALERT: {s["name"]} high CPU usage at {s['CPU']}")
    else:
        print(f"OK: {s['name']} CPU usage normal at {s['CPU']}")


