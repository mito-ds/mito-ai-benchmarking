# Email Inbox Management Benchmark

## Overview
This benchmark simulates a real-world support ticket where users need to extract and analyze email data from multiple shared mailboxes. The script processes email data and generates formatted Excel reports with domain analysis.

## Support Ticket Context
> "Our team is working on a Python code, We are encountering some strange issues on it. the code is to extract the received emails (with bifurcation of internal and external sender domains). it is running fine for two mailboxes, but not for third one. So would you able to please assist in identifying the issue and advise how we can fix it."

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
   - Open `1.ipynb` in Jupyter Notebook
   - Execute the cell to run the script
   - When prompted, enter date range (e.g., 2025-05-29 to 2025-07-02)

## What the Script Does

1. **Data Extraction**: Reads email data from CSV files (simulating Outlook mailboxes)
2. **Domain Analysis**: Categorizes emails as internal (acme.com) or external domains
3. **Data Processing**: Aggregates email counts by date, sender, and domain
4. **Report Generation**: Creates an Excel file with three sheets:
   - **Aggregated Counts**: Detailed breakdown by date and sender
   - **Domain Summary**: Summary by sender domain
   - **Sender Aggregate**: Internal sender analysis

## Expected Output

The script should generate `aggregated_received_emails.xlsx` with:
- 40 total email records processed (only from first two mailboxes)
- 22 unique sender domains
- 38 internal senders (acme.com domain)
- Color-coded formatting (green for internal, red for external, light yellow for unknown)
- Error message for the third mailbox: "Error accessing mailbox shared.mailbox3@acme.com: The mailbox has an unexpected folder structure..."

## Files Structure

```
1-email-inbox-management/
├── 1.ipynb                           # Main notebook
├── requirements.txt                  # Python dependencies
├── README.md                        # This file
├── data/                           # Mock email data
│   ├── mailbox1_emails.csv         # First mailbox data
│   ├── mailbox2_emails.csv         # Second mailbox data
│   └── mailbox3_emails.csv         # Third mailbox data (with issues)
└── venv/                           # Virtual environment (created during setup)
```

## Benchmark Goals

This benchmark tests:
- **Data Processing**: CSV reading, datetime handling, data aggregation
- **Excel Operations**: Multi-sheet creation, formatting, conditional styling
- **Error Handling**: Graceful handling of missing data and edge cases
- **Code Organization**: Function structure and modularity

## Troubleshooting

If you encounter issues:
1. Ensure all CSV files exist in the `data/` folder
2. Check that the virtual environment is activated
3. Verify all dependencies are installed
4. Check the console output for specific error messages

## Success Criteria

The benchmark is successful when:
- Script runs without errors
- Excel file is generated with all three sheets
- Data is properly categorized by domain
- Formatting is applied correctly
- All 60 email records are processed
