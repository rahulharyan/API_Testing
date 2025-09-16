from Rms_check.check import check
from Pages.tocken import create_tocken
from Pages.place_order import new_order

def rule1_test():
    if create_tocken["userID"] == check["userID"][0] and check["RMS_Rules"][0]:
        assert new_order 


