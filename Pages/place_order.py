import requests
import pandas as pd
import sys, os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from config.urls import place_order
from tocken import create_tocken
from config.urls import place_order

def new_order(order_data, headers):
    """Send order request."""
    response = requests.post(place_order, json=order_data, headers=headers)
    print(response.status_code, response.json())
   

def main():
    tokens_list = create_tocken()
    
    df = pd.read_excel(r"C:\Users\rahul.haryan\Desktop\9_sep_2025\Data\order_placement.xlsx")

    #Itreate upon the tockens {userID} & {token}

    for token in tokens_list:
        headers = {'Authorization': token['token']}
        client_id = token['userID']

        for _, row in df.iterrows():
            order_data = {
                "exchangeSegment": row["exchangeSegment"],
                "exchangeInstrumentID": int(row["exchangeInstrumentID"]),
                "productType": row["productType"],
                "orderType": row["orderType"],
                "orderSide": row["orderSide"],
                "timeInForce": row["timeInForce"],
                "disclosedQuantity": int(row["disclosedQuantity"]),
                "orderQuantity": int(row["orderQuantity"]),
                "limitPrice": float(row["limitPrice"]),
                "stopPrice": float(row["stopPrice"])
            }


            new_order(order_data, headers)



if __name__ == "__main__":
    main()



