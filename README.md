# 📊 End-to-End ETL & Data Analysis Project using Python, Pandas, Kaggle API, and SQL Server
📌 Project Overview

This project demonstrates a complete end-to-end ETL (Extract, Transform, Load) and Data Analysis pipeline using Python, Pandas, and Microsoft SQL Server.
The goal of this project is to:

- Extract real-world data using the Kaggle API
- Clean and transform raw data using Python and Pandas
- Load the processed data into Microsoft SQL Server
- Perform data analysis using SQL queries to generate meaningful insights

This project simulates a real-world data analytics workflow commonly used in industry.

🏗️ Project Architecture

Workflow Overview:

1. Data Extraction – Kaggle API
2. Data Transformation – Python (Pandas)
3. Data Loading – SQL Server
4. Data Analysis – SQL Queries

   ![Project Architecture](https://github.com/user-attachments/assets/e337bf0e-e90d-42f1-9ae0-bae396462095)

🛠️ Tech Stack & Tools Used

- Python – Core programming language
- Pandas – Data cleaning, transformation, and preprocessing
- Kaggle API – Automated dataset extraction
- Jupyter Notebook – Development and experimentation
- Microsoft SQL Server (MSSQL) – Data storage and analysis
- SQL – Querying, aggregation, and analytical insights

🔄 ETL Process Breakdown

1️⃣ Extract – Data Collection using Kaggle API
- Used Kaggle API to download the dataset directly into a Jupyter Notebook
- This approach ensures automation and reproducibility
- Raw data is stored locally for further processing
📌 Key benefits:
- No manual downloads
- Easy dataset updates
- Industry-standard data ingestion method

2️⃣ Transform – Data Cleaning & Processing using Pandas
- Performed multiple data transformation steps using Pandas, including:
- Handling missing and null values
- Standardizing column names
- Data type conversions
- Removing duplicate records
- Feature formatting for SQL compatibility
- Exporting clean data into a structured CSV file
📌 Output:
- A clean, analysis-ready CSV file (orders.csv)

3️⃣ Load – Data Loading into SQL Server
- Loaded the cleaned CSV file into Microsoft SQL Server
- Created structured database tables
- Ensured correct schema and data types
- Prepared data for SQL-based analysis
📌 This step bridges Python-based ETL with SQL analytics.

📈 Data Analysis using SQL
Once the data was loaded into SQL Server, analytical queries were written to:
- Analyze order trends
- Calculate key metrics and aggregations
- Perform grouping and filtering
- Generate insights using joins, aggregations, and conditions

✅ Key Learnings & Outcomes
- Built a complete ETL pipeline from scratch
- Integrated Python and SQL in a real-world analytics workflow
- Gained hands-on experience with Kaggle API
- Strengthened data cleaning, transformation, and SQL analysis skills
- Created a portfolio-ready project aligned with industry practices

🚀 How to Run This Project
1. Clone the repository
2. Set up Kaggle API credentials
3. Open **Orders_Data_Analysis.py**
4. Run all cells to extract and transform data
5. Load the generated CSV into SQL Server
6. Execute queries from **SQL_Code.sql** for analysis
