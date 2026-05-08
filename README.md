**Chicago Traffic Crash ETL Pipeline**



\## Project Overview

This project is an ETL (Extract, Transform, Load) pipeline that processes Chicago traffic crash data and migrates it into a structured PostgreSQL database. It utilizes \*\*SQLAlchemy 2.0\*\* and \*\*Pandas\*\* to handle a complex 65-column schema.



\## Tech Stack

\* \*\*Language:\*\* Python 3.x

\* \*\*Libraries:\*\* Pandas (Transformation), SQLAlchemy 2.0 (ORM/Load), Psycopg2 (Database Driver)

\* \*\*Database:\*\* PostgreSQL

\* \*\*Tooling:\*\* Jupyter Notebook (Initial EDA), pgAdmin (Verification)



\## Project Structure

\* `Transformation.ipynb`: Initial data cleaning and type conversion.

\* `models.py`: Declarative base and `CrashRecord` class mapping 65 columns.

\* `load\_data.py`: Automation script to load cleaned data into PostgreSQL.

\* `requirements.txt`: Python dependencies.



\## How to Run

1\. Install dependencies: `pip install -r requirements.txt`

2\. Configure your `.env` file with your PostgreSQL connection string.

3\. Run the load script: `python load\_data.py`



\## Features

\* \*\*Schema Integrity:\*\* Enforces Primary Keys and specific SQL data types.

\* \*\*Date Normalization:\*\* Converts string-based dates to SQL Timestamps.

\* \*\*Error Handling:\*\* Managed Unique Key violations and NaT (missing) values.

