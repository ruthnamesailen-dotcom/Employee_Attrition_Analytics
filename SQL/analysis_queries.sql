-- ============================================================
-- Employee Attrition Analytics
-- Analysis Queries
-- ============================================================

-- Query 1: Department Attrition
-- Which departments have the highest attrition?
SELECT
    e.Department,
    COUNT(*)                                                    AS TotalEmployees,
    SUM(CASE WHEN emp.Attrition = 'Yes' THEN 1 ELSE 0 END)     AS EmployeesLost,
    ROUND(
        SUM(CASE WHEN emp.Attrition = 'Yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 1
    )                                                           AS AttritionRate
FROM employees e
JOIN employment emp ON e.EmployeeID = emp.EmployeeID
GROUP BY e.Department
ORDER BY AttritionRate DESC;


-- Query 2: Overtime Impact
-- Does overtime increase attrition?
SELECT
    OverTime,
    COUNT(*)                                                    AS TotalEmployees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END)         AS EmployeesLost,
    ROUND(
        SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 1
    )                                                           AS AttritionRate
FROM employment
GROUP BY OverTime;


-- Query 3: Job Role Attrition
-- Which job roles lose the most employees?
SELECT
    e.JobRole,
    COUNT(*)                                                    AS TotalEmployees,
    SUM(CASE WHEN emp.Attrition = 'Yes' THEN 1 ELSE 0 END)     AS EmployeesLost,
    ROUND(
        SUM(CASE WHEN emp.Attrition = 'Yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 1
    )                                                           AS AttritionRate
FROM employees e
JOIN employment emp ON e.EmployeeID = emp.EmployeeID
GROUP BY e.JobRole
ORDER BY AttritionRate DESC;


-- Query 4: Salary vs Attrition
-- Does salary affect retention?
SELECT
    emp.Attrition,
    ROUND(AVG(emp.MonthlyIncome), 2)    AS AvgMonthlyIncome,
    MIN(emp.MonthlyIncome)              AS MinIncome,
    MAX(emp.MonthlyIncome)              AS MaxIncome
FROM employment emp
GROUP BY emp.Attrition;


-- Query 5: Average Tenure by Attrition
-- Do longer-tenured employees stay more?
SELECT
    Attrition,
    ROUND(AVG(YearsAtCompany), 1)       AS AvgYearsAtCompany,
    ROUND(AVG(YearsInCurrentRole), 1)   AS AvgYearsInRole
FROM employment
GROUP BY Attrition;