# THIS FILE EXTRACT ALL THE DATA FROM THE DATABASE OF POSTGRESQL 

import psycopg2 
import pandas as pd
import random 

try:
    
    conn = psycopg2.connect(
        host = "localhost",
        port = "********",
        database  = "projects",
        user = "*******",
        password = "********"
    )
    
    cur = conn.cursor()
    
    
    
    
    cur.execute(f"Select * from sales_transactions")
    
    # ALL TABLE DATA IS STORED IN THE RESULT
    result = cur.fetchall()
    
    # ALSO GETTING COLUMN NAME FROM THE TABLE 
    col_names = [desc[0] for desc in cur.description]
    
    # CREATING A DATA FRAME FROM THE DATA WHICH IS PRESENT IN PYTHON LIST ALONG WITH ITS COLUMN NAME
    df = pd.DataFrame(result,columns=col_names) 
    
    df.to_excel(f"data.xlsx",index=False)
    
    conn.close()
    print("\n DATA EXTRACTED SUCCESSFULLY ! ")
    print(f"\n DATA STORED IN THE FILE data.xlsx .")
except:
    print(" \nSOMETHING HAPPENED WRONG IN DATA EXTRACTION ! ")