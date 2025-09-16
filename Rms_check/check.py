import pandas as pd


def check():
    df =pd.read_excel("Data/RMS_Rules.xlsx")
    # print(df)
    ID = df['userID']
    Rules = df['RMS_Rules']
    print(ID,Rules)
    return df

a = check()
print(a["userID"][0])
print(a["RMS_Rules"][0])