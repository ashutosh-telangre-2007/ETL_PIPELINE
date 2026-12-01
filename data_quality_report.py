# THIS IS A SPECIAL FILE FOR GENERATING A DATA QUALITY REPORT

from data_transformation import df


print("="*30,end="")
print("DATA QUALITY REPORT",end="")
print("="*30)

print(f"\n 1.NEGATIVE QUANTITIES")
Negative_values = (df.select_dtypes(include='number')<0).sum()
print(Negative_values)


print(f"\n2. ZERO QUANTITIES")
Zero_quantities = (df.select_dtypes(include='number')==0).sum()
print(Zero_quantities)

print(f"\nDISCOUNT COLUMN WITH VALUES <0 AND >100")
count_less_zero = (df['discount']<0).sum()
print(f"\n DISCOUNTS LESS THAN 0  : {count_less_zero}")
count_less_zero = (df['discount']>10).sum()
print(f"DISCOUNTS GREATER THAN 100  : {count_less_zero}")
