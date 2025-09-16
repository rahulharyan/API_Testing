import requests
import pandas as pd
import sys, os

sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from config.urls import url3
from tocken import create_tocken


# All RMS Rules
Rules = {
    '1': 'Check the quantity > 0',
    '2': 'Check the Trigger price < order price',
    '3': 'Price greater than > 0'
}

# Users and their assigned RMS rules
users = {
    'user1': [1, 2],
    'user2': [3]
}


def check_rms_rules(user, order_data):
    """Check if the user's order satisfies assigned RMS rules."""
    if user not in users or not users[user]:
        print(f" {user} has no RMS rules assigned. Cannot place order.")
        return False

    for rule in users[user]:
        if rule == 1:  # quantity > 0
            if order_data["orderQuantity"] <= 0:
                print(f"❌ {user} failed RMS Rule 1: Quantity must be > 0")
                return False

        elif rule == 2:  # trigger price < order price
            if order_data["stopPrice"] >= order_data["limitPrice"]:
                print(f"❌ {user} failed RMS Rule 2: Trigger price must be < order price")
                return False

        elif rule == 3:  # price > 0
            if order_data["limitPrice"] <= 0:
                print(f"❌ {user} failed RMS Rule 3: Price must be > 0")
                return False

    return True  # all rules passed


def new_order(order_data, headers):
    """Send order request."""
    response = requests.post(url3, json=order_data, headers=headers)
    print(response.status_code)
    print(response.json())


def main():
    token = create_tocken()
    headers = {'Authorization': token}

    df = pd.read_excel('order_data.xlsx')

    for _, row in df.iterrows():
        userID = row["userID"]  # assuming Excel has a userID column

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

        # check if user has rules before placing order
        if check_rms_rules(userID, order_data):
            print(f"✅ {userID} passed all RMS checks. Placing order...")
            new_order(order_data, headers)
        else:
            print(f"⛔ Order not placed for {userID}")

if __name__ == "__main__":
    main()
