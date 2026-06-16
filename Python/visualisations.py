# ============================================================
# Employee Attrition Analytics
# visualisations.py
#
# Connects to the SQLite database and produces 5 charts
# that visualise the key attrition findings.
# Each chart is saved as a PNG into the Images folder.
# ============================================================

import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# ------------------------------------------------------------
# PATHS
# Same pattern as populate_tables.py — go up one level from
# the Python folder to reach the project root
# ------------------------------------------------------------
BASE_DIR   = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH    = os.path.join(BASE_DIR, 'Data', 'employee_attrition.db')
IMAGES_DIR = os.path.join(BASE_DIR, 'Images')

# ------------------------------------------------------------
# CONNECT TO DATABASE
# We pull data directly from SQLite into pandas DataFrames
# pd.read_sql_query() lets us write SQL and get a DataFrame back
# ------------------------------------------------------------
print("Connecting to database...")
conn = sqlite3.connect(DB_PATH)

# Load all three tables into DataFrames
employees   = pd.read_sql_query("SELECT * FROM employees",   conn)
employment  = pd.read_sql_query("SELECT * FROM employment",  conn)
satisfaction = pd.read_sql_query("SELECT * FROM satisfaction", conn)

# Merge all into one combined DataFrame for convenience
# We join on EmployeeID — same logic as our SQL JOIN queries
df = employees.merge(employment, on='EmployeeID').merge(satisfaction, on='EmployeeID')

conn.close()
print(f"Data loaded: {len(df)} employees\n")

# ------------------------------------------------------------
# STYLE SETTINGS
# seaborn's theme makes matplotlib charts look professional
# palette sets the default colour scheme
# ------------------------------------------------------------
sns.set_theme(style='whitegrid')
sns.set_palette('Set2')

# ============================================================
# CHART 1: Attrition Rate by Department (Bar Chart)
# Business Question 1 — Which departments have highest attrition?
# ============================================================
print("Creating Chart 1: Attrition by Department...")

# Calculate attrition rate per department
dept_attrition = df.groupby('Department').apply(
    lambda x: (x['Attrition'] == 'Yes').sum() / len(x) * 100
).reset_index()
dept_attrition.columns = ['Department', 'AttritionRate']
dept_attrition = dept_attrition.sort_values('AttritionRate', ascending=False)

fig, ax = plt.subplots(figsize=(8, 5))
bars = ax.bar(dept_attrition['Department'], dept_attrition['AttritionRate'],
              color=sns.color_palette('Set2', len(dept_attrition)))

# Add percentage labels on top of each bar
for bar, rate in zip(bars, dept_attrition['AttritionRate']):
    ax.text(bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 0.5,
            f'{rate:.1f}%',
            ha='center', va='bottom', fontweight='bold')

ax.set_title('Attrition Rate by Department', fontsize=14, fontweight='bold', pad=15)
ax.set_xlabel('Department', fontsize=11)
ax.set_ylabel('Attrition Rate (%)', fontsize=11)
ax.set_ylim(0, max(dept_attrition['AttritionRate']) + 5)

plt.tight_layout()
plt.savefig(os.path.join(IMAGES_DIR, 'chart1_attrition_by_department.png'), dpi=150)
plt.close()
print("   Saved: chart1_attrition_by_department.png")

# ============================================================
# CHART 2: Monthly Income Distribution by Attrition (Histogram)
# Business Question 4 — Does salary affect retention?
# ============================================================
print("Creating Chart 2: Salary Distribution...")

fig, ax = plt.subplots(figsize=(9, 5))

# Plot two overlapping histograms — one for Yes, one for No
# alpha makes them semi-transparent so both are visible
for label, colour in zip(['No', 'Yes'], ['steelblue', 'tomato']):
    subset = df[df['Attrition'] == label]['MonthlyIncome']
    ax.hist(subset, bins=30, alpha=0.6, label=f'Attrition: {label}',
            color=colour, edgecolor='white')

ax.axvline(df[df['Attrition'] == 'No']['MonthlyIncome'].mean(),
           color='steelblue', linestyle='--', linewidth=1.5, label='Avg Stayed')
ax.axvline(df[df['Attrition'] == 'Yes']['MonthlyIncome'].mean(),
           color='tomato', linestyle='--', linewidth=1.5, label='Avg Left')

ax.set_title('Monthly Income Distribution by Attrition', fontsize=14,
             fontweight='bold', pad=15)
ax.set_xlabel('Monthly Income ($)', fontsize=11)
ax.set_ylabel('Number of Employees', fontsize=11)
ax.legend()

plt.tight_layout()
plt.savefig(os.path.join(IMAGES_DIR, 'chart2_salary_distribution.png'), dpi=150)
plt.close()
print("   Saved: chart2_salary_distribution.png")

# ============================================================
# CHART 3: Age Distribution by Attrition (Box Plot)
# Business Question 5 — Do younger employees leave more?
# ============================================================
print("Creating Chart 3: Age vs Attrition...")

fig, ax = plt.subplots(figsize=(7, 5))

sns.boxplot(data=df, x='Attrition', y='Age',
            palette={'No': 'steelblue', 'Yes': 'tomato'},
            ax=ax)

ax.set_title('Age Distribution by Attrition', fontsize=14,
             fontweight='bold', pad=15)
ax.set_xlabel('Attrition', fontsize=11)
ax.set_ylabel('Age', fontsize=11)

# Add a quick explanation of what a box plot shows
ax.text(1.02, 0.5,
        'Box shows:\nMiddle line = median\nBox = middle 50%\nWhiskers = range',
        transform=ax.transAxes, fontsize=8,
        verticalalignment='center',
        bbox=dict(boxstyle='round', facecolor='lightyellow', alpha=0.8))

plt.tight_layout()
plt.savefig(os.path.join(IMAGES_DIR, 'chart3_age_vs_attrition.png'), dpi=150)
plt.close()
print("   Saved: chart3_age_vs_attrition.png")

# ============================================================
# CHART 4: Overtime vs Attrition (Bar Chart)
# Business Question 3 — Does overtime increase attrition?
# ============================================================
print("Creating Chart 4: Overtime vs Attrition...")

overtime_attrition = df.groupby('OverTime').apply(
    lambda x: (x['Attrition'] == 'Yes').sum() / len(x) * 100
).reset_index()
overtime_attrition.columns = ['OverTime', 'AttritionRate']

fig, ax = plt.subplots(figsize=(6, 5))
bars = ax.bar(overtime_attrition['OverTime'], overtime_attrition['AttritionRate'],
              color=['steelblue', 'tomato'], width=0.4)

for bar, rate in zip(bars, overtime_attrition['AttritionRate']):
    ax.text(bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 0.5,
            f'{rate:.1f}%',
            ha='center', va='bottom', fontsize=13, fontweight='bold')

ax.set_title('Attrition Rate by Overtime Status', fontsize=14,
             fontweight='bold', pad=15)
ax.set_xlabel('Works Overtime', fontsize=11)
ax.set_ylabel('Attrition Rate (%)', fontsize=11)
ax.set_ylim(0, max(overtime_attrition['AttritionRate']) + 8)

plt.tight_layout()
plt.savefig(os.path.join(IMAGES_DIR, 'chart4_overtime_vs_attrition.png'), dpi=150)
plt.close()
print("   Saved: chart4_overtime_vs_attrition.png")

# ============================================================
# CHART 5: Correlation Heatmap
# Business Question 9 — Which combination of factors predicts attrition?
# ============================================================
print("Creating Chart 5: Correlation Heatmap...")

# Convert Attrition to numeric so it can be correlated
# Yes = 1, No = 0
df['AttritionNum'] = (df['Attrition'] == 'Yes').astype(int)

# Select the columns we want to examine relationships between
corr_cols = [
    'AttritionNum', 'MonthlyIncome', 'Age',
    'YearsAtCompany', 'JobSatisfaction',
    'WorkLifeBalance', 'EnvironmentSatisfaction'
]

corr_matrix = df[corr_cols].corr()

# Rename for cleaner labels on the chart
corr_matrix.index = corr_matrix.columns = [
    'Attrition', 'Monthly Income', 'Age',
    'Years at Company', 'Job Satisfaction',
    'Work-Life Balance', 'Environment Sat.'
]

fig, ax = plt.subplots(figsize=(9, 7))
sns.heatmap(corr_matrix,
            annot=True,       # show numbers inside each cell
            fmt='.2f',        # 2 decimal places
            cmap='RdYlGn',    # red = negative, green = positive
            center=0,         # white at zero correlation
            square=True,
            linewidths=0.5,
            ax=ax)

ax.set_title('Correlation Heatmap — Attrition Factors', fontsize=14,
             fontweight='bold', pad=15)

plt.tight_layout()
plt.savefig(os.path.join(IMAGES_DIR, 'chart5_correlation_heatmap.png'), dpi=150)
plt.close()
print("   Saved: chart5_correlation_heatmap.png")

# ------------------------------------------------------------
# DONE
# ------------------------------------------------------------
print("\nAll 5 charts saved to the Images folder!")