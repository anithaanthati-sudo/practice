import requests


try:
    response = requests.get("https://api.github.com/users/this_user_does_not_exist_xyz99")
    response.raise_for_status()
   # print("Success")
except requests.exceptions.HTTPError as err:
    print(f"Status Code {err}")
