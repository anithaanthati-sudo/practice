import requests

# The URL endpoint we are sending data to
url = "https://jsonplaceholder.typicode.com/posts"

# 1. Prepare your data payload as a Python dictionary
deployment_log = {
    "environment": "production",

    "status": "SUCCESS",

    "deployed_by": "Anitha"
}

# 2. Send an HTTP POST request passing the dictionary into 'json='
response = requests.post(url, json=deployment_log)

if response.status_code == 201:
    print(f"Deployment record logged!")
    print(f" Server assigned ID : {response.json()['deployed_by']}")

else:
    print( f"Failed to log deployment! Status: {response.status_code}")