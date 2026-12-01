import pandas as pd
from sqlalchemy import create_engine
from data_transformation import df

engine = create_engine('postgresql+psycopg2://postgres:ash1234@localhost:5432/projects')

# LOADING TRANSFORMED DATA INTO A NEW TABLE 
df.to_sql(
    name='sales_transactions_new',   # Name of the new table to create
    con=engine,          
    if_exists='fail',
    index=False             
)

# CREATING A FILE OF RESULT
df.to_excel("filtered_records.xlsx",index=False)
