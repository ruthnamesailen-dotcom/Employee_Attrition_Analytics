# Employee_Attrition_Analytics
End-to-end workforce analytics project using SQLite, Python and Tableau
# Employee Attrition & Workforce Analytics

An end-to-end data analytics project investigating employee turnover using 
the IBM HR Analytics dataset (1,470 employees).

## Tools Used
- **SQLite** — relational database design and SQL analysis
- **Python** — data cleaning, analysis and visualisations
- **Tableau Public** — interactive dashboards
- **GitHub** — version control and portfolio hosting

## Business Questions Answered
1. Which departments have the highest attrition?
2. Which job roles lose the most employees?
3. Does overtime increase attrition?
4. Does salary affect employee retention?
5. Do younger employees leave more often?
6. Does job satisfaction influence attrition?
7. Does work-life balance affect retention?
8. Are employees with longer tenure more likely to stay?

## Key Findings
| Finding | Result |
|---|---|
| Overtime impact | Employees working overtime leave at 30.5% vs 10.4% |
| Highest risk department | Sales at 20.6% attrition rate |
| Highest risk job role | Sales Representatives at 39.8% |
| Salary gap | Leavers earned $2,045/month less on average |
| Age gap | Leavers averaged 33 years old vs 37 for stayers |

## Database Design
Three relational tables linked by EmployeeID:
- `employees` — demographics and organisational structure
- `employment` — income, tenure, overtime and attrition
- `satisfaction` — job, environment, relationship and work-life scores

## Tableau Dashboard
[View Interactive Dashboard](https://public.tableau.com/views/EmployeeAttritionandWorkforceAnalytics/DepartmentAnalysis?:language=en-US&:sid=&:redirect=auth&:display_count=n&:origin=viz_share_link)

## Project Structure
Employee-Attrition-Analytics/

├── Data/

│   ├── HR_Employee_Attrition.csv

│   ├── employee_attrition.db

│   └── tableau_data.csv

├── SQL/

│   ├── create_tables.sql

│   └── analysis_queries.sql

├── Python/

│   ├── populate_tables.py

│   ├── export_for_tableau.py

│   └── visualisations.py

├── Images/

│   ├── chart1_attrition_by_department.png

│   ├── chart2_salary_distribution.png

│   ├── chart3_age_vs_attrition.png

│   ├── chart4_overtime_vs_attrition.png

│   └── chart5_correlation_heatmap.png

└── README.md