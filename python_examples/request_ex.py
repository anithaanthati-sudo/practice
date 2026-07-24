import requests

# Send a GET request to a public API endpoint
response = requests.get("https://api.github.com")

# 1. Check the HTTP status code
print(f"Status Code: {response.status_code}")

# 2. Parse the JSON response body directly into a Python dictionary!
data = response.json()

print(f"GitHub API URL: {data['current_user_url']}")

