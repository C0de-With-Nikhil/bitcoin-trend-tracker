import os
import pandas as pd
import matplotlib.pyplot as plt
import mysql.connector
from dotenv import load_dotenv

# 1. Load credentials securely
load_dotenv()

conn = mysql.connector.connect(
    host=os.getenv("DB_HOST"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    database=os.getenv("DB_NAME")
)

print("Fetching data from MySQL (this might take a few seconds)...")

# 2. Write the SQL Query (Aggregation)
# We group the minute-data by DAY to calculate the daily average price.
query = """
SELECT 
    DATE(record_date) as trade_date, 
    AVG(close_price) as avg_daily_price
FROM bitcoin_historical 
GROUP BY DATE(record_date)
ORDER BY trade_date ASC;
"""

cursor = conn.cursor()
cursor.execute(query)
results = cursor.fetchall()

# 3. Load into Pandas
# We grab the column names directly from the SQL cursor
columns = [desc[0] for desc in cursor.description]
df = pd.DataFrame(results, columns=columns)

cursor.close()
conn.close()

# 4. Data Visualization with Matplotlib
print("Generating chart...")

# Convert the text date into a real DateTime object so Matplotlib formats the X-axis properly
df['trade_date'] = pd.to_datetime(df['trade_date'])

# Create a blank canvas that is 12 inches wide and 6 inches tall
plt.figure(figsize=(12, 6))

# Plot the X axis (Dates) and Y axis (Average Price)
plt.plot(df['trade_date'], df['avg_daily_price'], color='#F7931A', linewidth=1.5)

# Add titles and labels
plt.title('Bitcoin Average Daily Price Trend (2012 - 2021)', fontsize=16, fontweight='bold')
plt.xlabel('Year', fontsize=12)
plt.ylabel('Price in USD ($)', fontsize=12)

# Add a subtle grid to make it look professional
plt.grid(True, linestyle='--', alpha=0.5)

# Save the chart as an image file in your current folder
plt.savefig('bitcoin_price_trend.png', bbox_inches='tight')

print("Success! Check your VS Code file explorer for 'bitcoin_price_trend.png'.")