import json
import requests

response = requests.get("https://api.github.com")
#raw_text = response.text
data = json.loads(response.text)
print(data['current_user_url'])
print(response.status_code)
