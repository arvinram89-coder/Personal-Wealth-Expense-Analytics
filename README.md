

\# Personal Wealth \& Expense Analytics Platform
# Personal Wealth & Expense Analytics Platform

**Live Dashboard:** [Open the Interactive Dashboard](https://personal-wealth-expense-analytics-kijmjsgdgjwzcaau6qcahe.streamlit.app/)

**GitHub Repository:** [View Source Code](https://github.com/arvinram89-coder/Personal-Wealth-Expense-Analytics)



A simulated personal finance analytics platform built using PostgreSQL, Python and Streamlit.



\## Project Overview



This project demonstrates how financial data can be stored, processed and transformed into meaningful insights through an interactive dashboard.



The platform analyses simulated financial transactions, account balances, investment holdings and portfolio performance.



\## Technology Stack



\- PostgreSQL – Database management and SQL analysis

\- Python – Data processing and application logic

\- Streamlit – Interactive dashboard

\- Pandas – Data manipulation

\- SQLAlchemy – Database connectivity



\## Key Features



1\. Net Worth Overview

&#x20;  - Estimated net worth

&#x20;  - Cash balance

&#x20;  - Investment value



2\. Income \& Expense Analysis

&#x20;  - Expense breakdown by category

&#x20;  - Transaction analysis



3\. Monthly Savings Analysis

&#x20;  - Monthly income and expenses

&#x20;  - Savings trends

&#x20;  - Savings rate



4\. Portfolio Performance

&#x20;  - Investment holdings

&#x20;  - Asset allocation

&#x20;  - Portfolio value trends

&#x20;  - Investment performance



5\. Advanced Expense Insights

&#x20;  - Potential spending spikes

&#x20;  - Flagged expense analysis



6\. Cash Flow \& Account Analysis

&#x20;  - Account inflows and outflows

&#x20;  - Estimated account balances



7\. Interactive Transaction Explorer

&#x20;  - Date filtering

&#x20;  - Transaction type filtering

&#x20;  - Keyword search



\## Database Structure



The PostgreSQL database contains six main tables:



\- accounts

\- categories

\- transactions

\- securities

\- investment\_transactions

\- portfolio\_snapshots



It also includes twelve analytical SQL views used by the dashboard.



\## Running the Application



\### 1. Install dependencies



```bash

pip install -r requirements.txt

```



\### 2. Configure database credentials



Create `.streamlit/secrets.toml` with your own PostgreSQL connection details.



Do not upload this file or expose database passwords publicly.



\### 3. Launch the dashboard



```bash

streamlit run app.py

```



\## Important Data Disclaimer



All financial records, transactions, investment holdings and portfolio prices used in this project are simulated for educational and demonstration purposes. They do not represent actual financial records or investment performance.



\## Project Objective



The objective is to demonstrate practical skills in relational database design, SQL querying, Python application development, financial data analysis and interactive dashboard development.



