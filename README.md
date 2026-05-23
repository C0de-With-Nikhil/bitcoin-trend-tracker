# 📈 Bitcoin ETL Data Pipeline & Trend Analyzer

## 📝 Project Overview
An end-to-end Data Engineering and Analytics pipeline built in Python and MySQL. This project extracts over 6 million rows of minute-by-minute historical Bitcoin trading data (2012-2024), transforms and cleans the dataset, loads it into a local MySQL database, and generates analytical visualizations using Pandas and Matplotlib.

## 🛠️ Tech Stack
* **Language:** Python 3
* **Database:** MySQL
* **Libraries:** Pandas, Matplotlib, mysql-connector-python, python-dotenv
* **Concepts:** ETL (Extract, Transform, Load), Data Cleaning, Data Visualization, SQL Aggregation

## ⚙️ Architecture & Workflow
1.  **Extract:** Reads a massive CSV file in optimized chunks (10,000 rows at a time) to prevent memory overload.
2.  **Transform:** Cleans missing `NaN` values and converts UNIX timestamps into human-readable DATETIME formats using Pandas.
3.  **Load:** Securely inserts the transformed data into a MySQL relational database using batched queries for high performance.
4.  **Analyze:** Queries the database using SQL `GROUP BY` to aggregate millions of minute-by-minute records into daily averages.
5.  **Visualize:** Renders a clean, professional time-series line chart of Bitcoin's 12-year price history.

## 📊 Results
![Bitcoin Price Trend](bitcoin_price_trend.png)

## 🚀 How to Run Locally
1. Clone the repository.
2. Install the required libraries: `pip install -r requirements.txt`
3. Create a `.env` file based on `.env.example` with your local MySQL credentials.
4. Run the SQL schema to create the database (provided in code).
5. Run `python load_data.py` to execute the ETL pipeline.
6. Run `python analyze_trends.py` to generate the chart.