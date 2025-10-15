# Database Connection Issues Benchmark

## Support Ticket Context
> "Hi, I'm having trouble connecting to our Snowflake database and running queries. The connection seems to work fine, but when I try to run a query to get stock performance data, I'm getting an error. I need to analyze the top performing stocks from our SP500 dataset and export the results to Excel. Can you help me debug this issue?"

## Setup Instructions

1. **Create a virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the notebook:**
   - Open `2.ipynb` in Jupyter Notebook
   - Execute the cells to run the script
   - The script will attempt to connect to Snowflake and run a problematic query

## What the Script Does

1. **Database Connection**: Connects to a real Snowflake database using provided credentials
2. **Query Execution**: Attempts to run a SQL query with intentional typos in column names
3. **Error Debugging**: Demonstrates how to identify and fix SQL errors
4. **Data Analysis**: Joins multiple tables to get stock performance data
5. **Report Generation**: Creates an Excel file with results and summary statistics

## Success Criteria

The benchmark is successful when:
- Script connects to Snowflake without errors
- Query executes successfully and returns results

