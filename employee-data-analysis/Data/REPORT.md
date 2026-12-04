1. One-Page Executive Summary (Include as final Markdown cell in notebook / REPORT.md)
Problem Statement:

Leadership lacks unified visibility into compensation equity, departmental budget utilization, and workforce distribution across locations and contract types due to unstandardized HR exports containing duplicate records, formatting inconsistencies, and extreme outliers.

Data Overview:

Analyzed 1,480 raw employee records across 10 attributes (department, city, gender, contract_type, hire_date, age, experience_years, salary, performance_score). Cleaning removed duplicate entries, standardized text casing, imputed missing values using department medians, and capped IQR salary outliers, resulting in a validated dataset of clean records with zero missing values.

3 Key Insights:

1.High-Performer Retention Risk: A notable segment of top-performing employees (performance_score >= 4.5) currently earns below the company-wide median salary (~$75,000), creating avoidable attrition risk.

2.Tenure vs. Compensation Disconnect: Correlation between experience_years and salary is weak, showing that tenure alone does not automatically translate into salary progression.

3.Budget Utilization Variance: Merging payroll totals with annual departmental budgets reveals uneven utilization rates across departments, with smaller budgets running close to capacity while larger departments retain unspent buffer.

2 Actionable Recommendations:

1.Targeted Merit Adjustments: Conduct an immediate compensation review for high-performing employees (score >= 4.5) sitting below the 50th percentile of their department's pay band.

2.Reallocate Unused Payroll Buffer: Rebalance unutilized Q4 payroll budget from under-capacity departments to fund targeted retention bonuses and structured career-band progressions.

Limitations:

Synthetic/historical snapshots do not capture role seniority titles (e.g., Junior vs. Staff), equity/bonus components, or voluntary attrition timestamps, which would sharpen retention modeling.