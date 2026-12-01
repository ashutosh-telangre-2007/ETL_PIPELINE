# THIS FILE IS USED TO TRANSFORM THE DATA WHICH EXTRACTED BY THE data_extract.py file 

import pandas as pd 

# IMPORTING THE RAW DATA XLSX FILE BACK TO DATA_FRAME FOR THE TRANSFORMATIONS

df = pd.read_excel("raw_data.xlsx")

# A. STING CLEANING

# TRANSFORMATION NO.OF 1 [REMOVING THE LEADING AND TRAILING SPACES FROM customer_name]
df["customer_name"] = df["customer_name"].str.strip()

#T2 [Converting customer names into proper case.]
df["customer_name"] = df['customer_name'].str.upper()

#T3 [Converting all email addresses to lowercase]
df["email"] = df["email"].str.lower()

#T4 [Remove spaces from email addresses]
df["email"] = df["email"].str.strip()

#T5 [Converting city names into proper case]
df['city'] = df['city'].str.strip()
df["city"] = df["city"].str.capitalize()

#T6 [Standardize state names]
df['state'] = df["state"].str.strip()
df['state'] = df['state'].str.capitalize()

#T7 [Standardize product names]
df['product_name'] = df["product_name"].str.strip()
df['product_name'] = df['product_name'].str.capitalize()

#T8 [Standardize category names]
df['category'] = df['category'].str.strip()
df['category'] = df['category'].str.capitalize()

#T8 [Standardize payment methods]
df['payment_method'] = df['payment_method'].str.strip()
df['payment_method'] = df['payment_method'].str.capitalize()


#T8 [Standardize payment methods]
df['order_status'] = df['order_status'].str.strip()
df['order_status'] = df['order_status'].str.capitalize()


#  B .Handling missing values

#T1 [Replace missing customer emails with "mot provide label"]
df['email'] = df['email'].fillna("Missing Email")

# C. Business Logic Transformations

#T1 CALCULATE TOTAL_AMOUNT PROPERLY AND SUBTRACT DISCOUNT FROM THAT
df['total_amount'] = (df['quantity'] * df['unit_price']) * (1-(df['discount'])/100)


