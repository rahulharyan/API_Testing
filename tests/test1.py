import json
import os
import sys

# project root
BASE_DIR = os.path.dirname(os.path.dirname(__file__))
sys.path.append(BASE_DIR)   

# now import works
from Pages.place_order import new_order

# path of your rules.json
user_rules = os.path.join(BASE_DIR, "user_Rules", "user_rulles.json")

# load rules.json
with open(user_rules, "r") as f:
    data = json.load(f)

print(data)


def check_price():
    
