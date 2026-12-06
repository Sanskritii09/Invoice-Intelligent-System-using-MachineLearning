# data_processing.py
import os
import sqlite3
import pandas as pd
# In data_processing.py, change these 2 lines

def load_and_clean():
    # Only convert if CSV does NOT exist already
    if not os.path.exists("data/vendor_invoice.csv"):
        print("CSV not found, converting now...")
        conn = sqlite3.connect("data/inventory.db")
        df = pd.read_sql("SELECT * FROM vendor_invoice", conn)
        df.to_csv("data/vendor_invoice.csv", index=False)
        print("Converted!")
    else:
        print("CSV already exists, skipping conversion")

    data = pd.read_csv("data/vendor_invoice.csv")

    # Your correlation check from notebook
    correlation = data[['Quantity','Dollars','Freight']].corr()
    print(correlation)

    X = data[['Quantity','Dollars']]
    Y = data['Freight']
    return X, Y, data