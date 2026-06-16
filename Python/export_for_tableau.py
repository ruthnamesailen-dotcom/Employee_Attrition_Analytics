# ============================================================
# Employee Attrition Analytics
# export_for_tableau.py
#
# Merges all 3 database tables into one flat CSV file
# that Tableau can connect to directly
# ============================================================

import sqlite3
import pandas as pd
import os

BASE_DIR  = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH   = os.path.join(BASE_DIR, 'Data', 'employee_attrition.db')
OUT_PATH  = os.path.join(BASE_DIR, 'Data', 'tableau_data.csv')

print("Connecting to database...")
conn = sqlite3.connect(DB_PATH)

# Pull all three tables
employees    = pd.read_sql_query("SELECT * FROM employees",    conn)
employment   = pd.read_sql_query("SELECT * FROM employment",   conn)
satisfaction = pd.read_sql_query("SELECT * FROM satisfaction", conn)
conn.close()

# Merge into one flat table
df = employees.merge(employment, on='EmployeeID').merge(satisfaction, on='EmployeeID')

# Add a numeric attrition column (useful for Tableau calculations)
df['AttritionNum'] = (df['Attrition'] == 'Yes').astype(int)

# Export
df.to_csv(OUT_PATH, index=False)
print(f"Exported {len(df)} rows to: {OUT_PATH}")
print("Columns:", list(df.columns))
print("\nDone! Ready for Tableau.")