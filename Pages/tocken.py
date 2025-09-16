import requests
import pandas as pd
import sys, os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from config.urls import token_url
from keys import create_app_key


def create_tocken():
    users_keys = create_app_key()
    print(users_keys)

    all_tokens = []

    for users in users_keys:
        secretKey = users['secretKey']
        appKey = users['appKey']
        userID = users['userID']

        data = {
            "secretKey": secretKey,
            "appKey": appKey,
            "source": "WEBAPI"
        }

        try:
            print(data)
            response  = requests.post(url=token_url , json=data , timeout=10)
            response.raise_for_status()
            print("debug",response.text)
            obj_data = response.json()

            if "result" in obj_data and "token" in obj_data["result"]:
                token = obj_data["result"]["token"]
                print(f"Token Generated for {userID} : {token}")

                all_tokens.append({
                    "userID": userID,
                    "token": token
                })

            else:
                print(f'Tocken are not found in responce for {userID}')

        except requests.exceptions.RequestException as e:
            print(f" Request failed for {userID}: {e}")
        except ValueError:
            print(f" Response not JSON for {userID}")
        except Exception as e:
            print(f" Unexpected error for {userID}: {e}")

    return all_tokens


if __name__ == "__main__":
    tokens = create_tocken()
    print("\nAll generated tokens:")
    print(tokens)