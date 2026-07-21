
response_code = 404


if response_code == 200:
    print("SUCCESS: Endpoint is healthy.")
elif response_code == 404:
    print("ERROR: Resource not found.")
elif response_code == 500:
    print("ERROR: Internal server error.")
else:
    print(f"UNKNOWN: Received status code {response_code}.")