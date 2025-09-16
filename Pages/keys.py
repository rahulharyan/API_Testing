import requests
import pandas as pd
import sys, os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from config.urls import get_keys


def create_app_key():
    path = "C:\\Users\\rahul.haryan\\Desktop\\9_sep_2025\\Data\\user_data.xlsx"
    df = pd.read_excel(path)

    all_keys = []

    for _, row in df.iterrows():
        userID = row['userID']
        appType = int(row['appType'])
        appName = row['appName']
        panNo = row['panNo']

        print(userID,appType,appName,panNo)
        data = {'userID' : userID , 'appType': appType , 'appName' : appName , 'panNo' :panNo}

        try:
            response = requests.post(get_keys, json=data, timeout=10)
            response.raise_for_status()

            res_json = response.json()
            print(response.status_code)
            
            if "result" in res_json:
                secretKey = res_json["result"].get("secretKey")
                appKey = res_json["result"].get("appKey")
            else:
                secretKey = None
                appKey = None
                
            all_keys.append({
                "userID" :userID,
                "secretKey" : secretKey,
                "appKey" : appKey
            })
                
        except requests.exceptions.RequestException as e:
            print(f" Request failed for user {userID}: {e}")
        except ValueError:
            print(f" Response not JSON for user {userID}: {response.text}")
        except Exception as e:
            print(f" Unexpected error for user {userID}: {e}")

    return all_keys
    


print(create_app_key())