\# Log \& Cost Analyzer



\## Description

A Python application that analyses application logs and billing data. It counts errors and warnings by service, checks team spending against budgets, and generates JSON and CSV reports.



\## Features

\- Reads application log files.

\- Skips malformed log entries.

\- Counts ERROR and WARNING messages by service.

\- Calculates team costs and compares them with budgets.

\- Generates JSON and CSV reports.

\- Displays summaries using tabulate.



\## Requirements

\- Python 3

\- tabulate



\## Installation

Install the required package:



```bash

python -m pip install -r requirements.txt

```



\## Usage

Run the application with:



```bash

python main.py app.log billing.csv

```



\## Input files

\- `app.log`: application log entries.

\- `billing.csv`: team costs and budgets.



\## Output files

\- `report.json`: JSON summary.

\- `report.csv`: CSV summary.



\## Project structure



```text

log-cost-analyzer/

├── main.py

├── parsers.py

├── report.py

├── app.log

├── billing.csv

├── requirements.txt

├── .gitignore

├── README.md

├── report.json

└── report.csv

```



\## Author

Python coursework submission.

