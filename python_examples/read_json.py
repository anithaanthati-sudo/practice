import json  # Built-in library, no need to install anything!

# Imagine this string came from a config file or API response
json_data = '{"server": "web-01", "port": 80, "active": true}'

# Convert JSON string to a Python Dictionary using json.loads()
data = json.loads(json_data)

# Now you can use it just like any Python dictionary!
print(f"Connecting to {data['server']} on port {data['port']} is {data['active']}")