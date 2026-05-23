import os
import pandas as pd
import mysql.connector
from dotenv import load_dotenv

# 1. Load credentials from your .env file
load_dotenv()

# 2. Connect to the MySQL database
conn = mysql.connector.connect(
    host=os.getenv("DB_HOST"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    database=os.getenv("DB_NAME")
)
cursor = conn.cursor()

# 3. Define the SQL query for inserting data (UPDATED for your columns)
insert_query = """
INSERT INTO bitcoin_historical (
    timestamp_unix, record_date, open_price, high_price, low_price, close_price, volume
) VALUES (%s, %s, %s, %s, %s, %s, %s)
"""

csv_filename = "btcusd_1-min_data.csv" 
chunk_size = 10000 

print("Starting data pipeline...")

# 4. Process the CSV in chunks 
for i, chunk in enumerate(pd.read_csv(csv_filename, chunksize=chunk_size)):
    
    # Drop rows where 'Open' is NaN
    chunk = chunk.dropna(subset=['Open'])
    
    # Convert UNIX timestamp to standard Date & Time
    chunk['record_date'] = pd.to_datetime(chunk['Timestamp'], unit='s')
    
    # --- LOAD (UPDATED mapping to match your exact CSV headers) ---
    data_to_insert = [
        (
            row['Timestamp'], 
            row['record_date'].strftime('%Y-%m-%d %H:%M:%S'), 
            row['Open'], 
            row['High'], 
            row['Low'], 
            row['Close'], 
            row['Volume']
        )
        for _, row in chunk.iterrows()
    ]
    
    if data_to_insert:
        cursor.executemany(insert_query, data_to_insert)
        conn.commit()
        
    print(f"Processed chunk {i+1} ({len(data_to_insert)} rows inserted)")
    
    

cursor.close()
conn.close()
print("Pipeline execution finished.")