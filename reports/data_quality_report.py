# THIS IS A SPECIAL FILE FOR GENERATING A DATA QUALITY REPORT

from data_transformation import df


print("="*30,end="")
print("DATA QUALITY REPORT",end="")
print("="*30)

print(f"\n 1.NEGATIVE QUANTITIES")

num_cols = df.select_dtypes(include='number') # hold count of int columns


Negative_values = (num_cols<0).sum() # hold column less that value 0
print(Negative_values)
negative_rows = df[(num_cols < 0).any(axis=1)] # hold data frame contain negative values
print(negative_rows)


print(f"\n2. ZERO QUANTITIES")

Zero_quantities = (df.select_dtypes(include='number')==0).sum()
print(Zero_quantities)
zero_value_rows = df[(num_cols==0).any(axis=1)]
print(zero_value_rows)


print(f"\n3. DISCOUNT COLUMN WITH VALUES <0 AND >100")
count_less_zero = (df['discount']<0).sum()
print(f"\n DISCOUNTS LESS THAN 0  : {count_less_zero}")
count_less_zero = (df['discount']>10).sum()
print(f"DISCOUNTS GREATER THAN 100  : {count_less_zero}")


print("\n4. INCORRECT EMAIL FORMATS ")


# Standard email format pattern: text@domain.extension
email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'

# Identify rows that do NOT match the pattern (na=False ignores actual NaN nulls)
invalid_mask = ~df['email'].str.contains(email_pattern, regex=True, na=False)

print(f"\nINVALID EMAIL COUNT : {invalid_mask.sum()}")
invalid_email_rows = df[invalid_mask]
print(invalid_email_rows)


# Checking whether delivered orders have shipping dates

delivered_orders = df[df['order_status']=="Delivered"]
missing_shipping_date = delivered_orders[delivered_orders['shipping_date'].isna()]
print(f"\nMISSING SHIPPING DATE FOR DELIVERED ORDERS COUNT : {len(missing_shipping_date)}")

# CHECKING DUPLICATES 

duplicates_by_id = df[df.duplicated(subset=["customer_id"], keep=False)]
print(duplicates_by_id)