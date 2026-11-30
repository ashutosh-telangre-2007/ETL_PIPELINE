# THIS FILE EXTRACT ALL THE DATA FROM THE DATABASE OF POSTGRESQL 

import psycopg2 
import pandas as pd
import random 

try:
    
    conn = psycopg2.connect(
        host = "localhost",
        port = "5432",
        database  = "projects",
        user = "postgres",
        password = "ash1234"
    )
    
    cur = conn.cursor()
    
    table_name = input("Enter the table name : ")
    
    
    cur.execute(f"Select * from {table_name}")
    
    # ALL TABLE DATA IS STORED IN THE RESULT
    result = cur.fetchall()
    
    # ALSO GETTING COLUMN NAME FROM THE TABLE 
    col_names = [desc[0] for desc in cur.description]
    
    # CREATING A DATA FRAME FROM THE DATA WHICH IS PRESENT IN PYTHON LIST ALONG WITH ITS COLUMN NAME
    df = pd.DataFrame(result,columns=col_names) 
    
    filename = input("\n Enter filename (for storing extracted data) : ")
    df.to_excel(f"{filename}.xlsx",index=False)
    
    conn.close()
    print("\n DATA EXTRACTED SUCCESSFULLY ! ")
    print(f"\n DATA STORED IN THE FILE {filename}.xlsx .")
except:
    print(" \nSOMETHING HAPPENED WRONG IN DATA EXTRACTION ! ")