"""
Generates a realistic synthetic HR dataset for analytics purposes.
Correlations are deliberately baked in (overtime -> attrition, satisfaction -> attrition,
tenure -> income, etc.) so the analysis has real signal to find, like a real HR dataset would.
"""
import numpy as np
import pandas as pd

np.random.seed(42)
N = 1500

departments = {
    "Sales": {"weight": 0.28, "roles": ["Sales Executive", "Sales Representative", "Sales Manager"], "base_salary": (35000, 95000)},
    "Research & Development": {"weight": 0.32, "roles": ["Research Scientist", "Laboratory Technician", "Manufacturing Director", "R&D Manager"], "base_salary": (32000, 105000)},
    "Human Resources": {"weight": 0.08, "roles": ["HR Specialist", "HR Manager", "Recruiter"], "base_salary": (30000, 90000)},
    "Engineering": {"weight": 0.20, "roles": ["Software Engineer", "Data Analyst", "DevOps Engineer", "Engineering Manager"], "base_salary": (45000, 130000)},
    "Finance": {"weight": 0.07, "roles": ["Financial Analyst", "Accountant", "Finance Manager"], "base_salary": (38000, 110000)},
    "Marketing": {"weight": 0.05, "roles": ["Marketing Specialist", "Marketing Manager", "Content Strategist"], "base_salary": (34000, 95000)},
}

dept_names = list(departments.keys())
dept_probs = [departments[d]["weight"] for d in dept_names]

education_fields = ["Life Sciences", "Medical", "Marketing", "Technical Degree", "Business", "Human Resources", "Other"]
marital_status = ["Single", "Married", "Divorced"]
business_travel = ["Non-Travel", "Travel_Rarely", "Travel_Frequently"]

rows = []
for i in range(1, N + 1):
    dept = np.random.choice(dept_names, p=dept_probs)
    role = np.random.choice(departments[dept]["roles"])
    age = int(np.clip(np.random.normal(37, 9), 20, 60))
    gender = np.random.choice(["Male", "Female"], p=[0.57, 0.43])
    years_at_company = int(np.clip(np.random.exponential(5), 0, 37))
    years_at_company = min(years_at_company, age - 18)
    job_level = int(np.clip(1 + years_at_company // 4 + np.random.randint(-1, 2), 1, 5))

    lo, hi = departments[dept]["base_salary"]
    salary_base = lo + (hi - lo) * ((job_level - 1) / 4)
    monthly_income = int(np.clip(np.random.normal(salary_base, salary_base * 0.12), lo * 0.85, hi * 1.15) / 12)

    distance_from_home = int(np.clip(np.random.exponential(8), 1, 45))
    job_satisfaction = np.random.choice([1, 2, 3, 4], p=[0.12, 0.18, 0.35, 0.35])
    env_satisfaction = np.random.choice([1, 2, 3, 4], p=[0.13, 0.19, 0.34, 0.34])
    work_life_balance = np.random.choice([1, 2, 3, 4], p=[0.10, 0.24, 0.44, 0.22])
    overtime = np.random.choice(["Yes", "No"], p=[0.29, 0.71])
    performance_rating = np.random.choice([3, 4], p=[0.85, 0.15])
    training_times = np.random.randint(0, 7)
    num_companies_worked = int(np.clip(np.random.poisson(2.5), 0, 9))
    years_since_promotion = int(np.clip(np.random.exponential(2.2), 0, min(15, years_at_company)))
    years_with_manager = int(np.clip(np.random.exponential(3.5), 0, years_at_company))
    education = np.random.choice([1, 2, 3, 4, 5], p=[0.08, 0.22, 0.38, 0.24, 0.08])
    education_field = np.random.choice(education_fields)
    marital = np.random.choice(marital_status, p=[0.32, 0.46, 0.22])
    travel = np.random.choice(business_travel, p=[0.10, 0.71, 0.19])
    stock_option = np.random.choice([0, 1, 2, 3], p=[0.42, 0.31, 0.20, 0.07])

    # ---- Attrition probability model (the "real signal") ----
    risk = 0.06
    if overtime == "Yes": risk += 0.16
    if job_satisfaction == 1: risk += 0.14
    elif job_satisfaction == 2: risk += 0.06
    if work_life_balance == 1: risk += 0.10
    if env_satisfaction == 1: risk += 0.08
    if years_at_company <= 1: risk += 0.12
    if distance_from_home > 20: risk += 0.07
    if job_level == 1 and monthly_income < 2800: risk += 0.08
    if age < 26: risk += 0.06
    if years_since_promotion > 6: risk += 0.05
    if marital == "Single": risk += 0.04
    if stock_option == 0: risk += 0.03
    risk = np.clip(risk, 0.02, 0.85)
    attrition = np.random.choice(["Yes", "No"], p=[risk, 1 - risk])

    hire_year = 2024 - years_at_company
    hire_month = np.random.randint(1, 13)

    rows.append({
        "EmployeeID": f"E{1000+i}",
        "Age": age,
        "Gender": gender,
        "Department": dept,
        "JobRole": role,
        "JobLevel": job_level,
        "MonthlyIncome": monthly_income,
        "HireDate": f"{hire_year}-{hire_month:02d}-01",
        "YearsAtCompany": years_at_company,
        "YearsInCurrentRole": min(years_at_company, int(np.clip(np.random.exponential(3), 0, years_at_company))),
        "YearsSinceLastPromotion": years_since_promotion,
        "YearsWithCurrManager": years_with_manager,
        "DistanceFromHome": distance_from_home,
        "Education": education,
        "EducationField": education_field,
        "MaritalStatus": marital,
        "BusinessTravel": travel,
        "OverTime": overtime,
        "JobSatisfaction": job_satisfaction,
        "EnvironmentSatisfaction": env_satisfaction,
        "WorkLifeBalance": work_life_balance,
        "PerformanceRating": performance_rating,
        "TrainingTimesLastYear": training_times,
        "NumCompaniesWorked": num_companies_worked,
        "StockOptionLevel": stock_option,
        "Attrition": attrition,
    })

df = pd.DataFrame(rows)
df.to_csv("/home/claude/HR_Employee_Data.csv", index=False)
print(df.shape)
print(df["Attrition"].value_counts(normalize=True))
print(df.head(3).to_string())
