# THIS IS A SPECIAL FILE FOR GENERATING A DATA QUALITY REPORT

from data_transformation import df


print("="*30,end="")
print("DATA QUALITY REPORT",end="")
print("="*30)

print(f"\n 1.NEGATIVE QUANTITIES \n")
Negative_values = (df.select_dtypes(include='number')<0).sum()
print(Negative_values)


print(f"\n2. ZERO QUANTITIES \n")
Zero_quantities = (df.select_dtypes(include='number')==0).sum()
print(Zero_quantities)
