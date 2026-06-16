# ============================================================
# Employee Attrition Analytics
# populate_tables.py
#
# Reads the source CSV, splits it into 3 tables,
# and loads everything into the SQLite database.
# ============================================================

import sqlite3
import pandas as pd
import os

# ------------------------------------------------------------
# PATHS
# os.path.abspath(__file__) gets the full path of THIS script
# We go up one level (..) to reach the project root
# Then point to the Data and SQL folders from there
# ------------------------------------------------------------
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, 'Data')
SQL_DIR  = os.path.join(BASE_DIR, 'SQL')

CSV_PATH = os.path.join(DATA_DIR, 'HR_Employee_Attrition.csv')
DB_PATH  = os.path.join(DATA_DIR, 'employee_attrition.db')
SQL_PATH = os.path.join(SQL_DIR,  'create_tables.sql')

# ------------------------------------------------------------
# STEP 1: Load the CSV into a pandas DataFrame
# encoding='utf-8-sig' handles the hidden byte-order marker
# that Microsoft sometimes adds to CSV files
# ------------------------------------------------------------
print("Step 1: Loading CSV...")
df = pd.read_csv(CSV_PATH, encoding='utf-8-sig')
print(f"         {len(df)} rows loaded, {len(df.columns)} columns found")

# ------------------------------------------------------------
# STEP 2: Rename EmployeeNumber to EmployeeID
# The dataset calls it EmployeeNumber — we rename it to match
# our database design
# ------------------------------------------------------------
df = df.rename(columns={'EmployeeNumber': 'EmployeeID'})

# ------------------------------------------------------------
# STEP 3: Split into the 3 table DataFrames
# Each table gets only the columns it needs
# ------------------------------------------------------------
print("Step 2: Splitting data into 3 tables...")

employees_df = df[[
    'EmployeeID', 'Age', 'Gender', 'MaritalStatus',
    'Education', 'Department', 'JobRole'
]].copy()

employment_df = df[[
    'EmployeeID', 'MonthlyIncome', 'YearsAtCompany',
    'YearsInCurrentRole', 'BusinessTravel', 'OverTime', 'Attrition'
]].copy()

satisfaction_df = df[[
    'EmployeeID', 'JobSatisfaction', 'EnvironmentSatisfaction',
    'RelationshipSatisfaction', 'WorkLifeBalance'
]].copy()

# ------------------------------------------------------------
# STEP 4: Connect to SQLite
# If the .db file doesn't exist yet, sqlite3 creates it
# automatically — that's one of SQLite's conveniences
# ------------------------------------------------------------
print("Step 3: Connecting to database...")
conn = sqlite3.connect(DB_PATH)
print(f"         Database at: {DB_PATH}")

# ------------------------------------------------------------
# STEP 5: Run create_tables.sql to build the empty tables
# executescript() runs multi-statement SQL files
# ------------------------------------------------------------
print("Step 4: Creating tables from SQL schema...")
with open(SQL_PATH, 'r') as f:
    sql_script = f.read()
conn.executescript(sql_script)
print("         Tables created successfully")

# ------------------------------------------------------------
# STEP 6: Insert data
# to_sql() writes a DataFrame directly into a database table
# if_exists='append' adds rows without overwriting the table
# index=False means don't write the pandas row number as a column
# ------------------------------------------------------------
print("Step 5: Inserting data...")

employees_df.to_sql('employees',    conn, if_exists='append', index=False)
employment_df.to_sql('employment',  conn, if_exists='append', index=False)
satisfaction_df.to_sql('satisfaction', conn, if_exists='append', index=False)

# ------------------------------------------------------------
# STEP 7: Verify — count rows in each table to confirm
# ------------------------------------------------------------
print("\nVerification — row counts:")
cursor = conn.cursor()
for table in ['employees', 'employment', 'satisfaction']:
    cursor.execute(f"SELECT COUNT(*) FROM {table}")
    count = cursor.fetchone()[0]
    print(f"   {table:20s}: {count} rows")

# ------------------------------------------------------------
# STEP 8: Save and close the connection
# Always commit and close — like saving a file
# ------------------------------------------------------------
conn.commit()
conn.close()

print("\nDone! Database created successfully.")
print(f"Open DB Browser and load: {DB_PATH}")