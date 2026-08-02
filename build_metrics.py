import pandas as pd
import numpy as np
import json

df = pd.read_csv("HR_Employee_Data.csv")
df["Attrition_Flag"] = (df["Attrition"] == "Yes").astype(int)

def pct(x, n=1):
    return round(float(x) * 100, n)

# ---------- Top-line KPIs ----------
total_headcount = len(df)
attrition_count = int(df["Attrition_Flag"].sum())
attrition_rate = pct(df["Attrition_Flag"].mean())
avg_income = round(df["MonthlyIncome"].mean(), 0)
avg_tenure = round(df["YearsAtCompany"].mean(), 1)
avg_satisfaction = round(df["JobSatisfaction"].mean(), 2)
overtime_rate = pct((df["OverTime"] == "Yes").mean())

kpis = {
    "total_headcount": total_headcount,
    "attrition_count": attrition_count,
    "attrition_rate": attrition_rate,
    "avg_monthly_income": int(avg_income),
    "avg_tenure": avg_tenure,
    "avg_satisfaction": avg_satisfaction,
    "overtime_rate": overtime_rate,
}

# ---------- Department breakdown ----------
dept = df.groupby("Department").agg(
    headcount=("EmployeeID", "count"),
    attrition_rate=("Attrition_Flag", "mean"),
    avg_income=("MonthlyIncome", "mean"),
    avg_satisfaction=("JobSatisfaction", "mean"),
).reset_index()
dept["attrition_rate"] = (dept["attrition_rate"] * 100).round(1)
dept["avg_income"] = dept["avg_income"].round(0).astype(int)
dept["avg_satisfaction"] = dept["avg_satisfaction"].round(2)
dept = dept.sort_values("headcount", ascending=False)

# ---------- Attrition by key drivers ----------
def attrition_by(col):
    g = df.groupby(col)["Attrition_Flag"].agg(["mean", "count"]).reset_index()
    g["mean"] = (g["mean"] * 100).round(1)
    g.columns = [col, "attrition_rate", "count"]
    return g.to_dict(orient="records")

by_overtime = attrition_by("OverTime")
by_satisfaction = attrition_by("JobSatisfaction")
by_worklife = attrition_by("WorkLifeBalance")
by_joblevel = attrition_by("JobLevel")
by_travel = attrition_by("BusinessTravel")

# ---------- Tenure buckets ----------
bins = [-1, 1, 3, 5, 10, 40]
labels = ["0-1 yrs", "2-3 yrs", "4-5 yrs", "6-10 yrs", "10+ yrs"]
df["TenureBucket"] = pd.cut(df["YearsAtCompany"], bins=bins, labels=labels)
tenure = df.groupby("TenureBucket", observed=True)["Attrition_Flag"].agg(["mean", "count"]).reset_index()
tenure["mean"] = (tenure["mean"] * 100).round(1)
tenure.columns = ["bucket", "attrition_rate", "count"]

# ---------- Age distribution ----------
age_bins = [17, 25, 30, 35, 40, 45, 50, 60]
age_labels = ["18-25", "26-30", "31-35", "36-40", "41-45", "46-50", "51-60"]
df["AgeBucket"] = pd.cut(df["Age"], bins=age_bins, labels=age_labels)
age_dist = df.groupby("AgeBucket", observed=True).agg(
    count=("EmployeeID", "count"),
    attrition_rate=("Attrition_Flag", "mean")
).reset_index()
age_dist["attrition_rate"] = (age_dist["attrition_rate"] * 100).round(1)

# ---------- Gender pay & headcount ----------
gender = df.groupby("Gender").agg(
    headcount=("EmployeeID", "count"),
    avg_income=("MonthlyIncome", "mean"),
    attrition_rate=("Attrition_Flag", "mean"),
).reset_index()
gender["avg_income"] = gender["avg_income"].round(0).astype(int)
gender["attrition_rate"] = (gender["attrition_rate"] * 100).round(1)

# ---------- Income by job level & department (for pay equity view) ----------
income_by_level = df.groupby("JobLevel")["MonthlyIncome"].mean().round(0).astype(int).reset_index()

# ---------- Satisfaction correlation matrix (numeric) ----------
corr_cols = ["JobSatisfaction", "EnvironmentSatisfaction", "WorkLifeBalance", "MonthlyIncome",
             "YearsAtCompany", "DistanceFromHome", "Attrition_Flag"]
corr = df[corr_cols].corr().round(2)

# ---------- Role-level attrition (top risk roles) ----------
role = df.groupby("JobRole").agg(
    headcount=("EmployeeID", "count"),
    attrition_rate=("Attrition_Flag", "mean"),
    avg_income=("MonthlyIncome", "mean"),
).reset_index()
role["attrition_rate"] = (role["attrition_rate"] * 100).round(1)
role["avg_income"] = role["avg_income"].round(0).astype(int)
role = role.sort_values("attrition_rate", ascending=False)

output = {
    "kpis": kpis,
    "department": dept.to_dict(orient="records"),
    "by_overtime": by_overtime,
    "by_satisfaction": by_satisfaction,
    "by_worklife": by_worklife,
    "by_joblevel": by_joblevel,
    "by_travel": by_travel,
    "tenure": tenure.to_dict(orient="records"),
    "age_dist": age_dist.to_dict(orient="records"),
    "gender": gender.to_dict(orient="records"),
    "income_by_level": income_by_level.to_dict(orient="records"),
    "role": role.to_dict(orient="records"),
    "correlation": {
        "columns": corr_cols,
        "matrix": corr.values.tolist()
    },
}

# Slim columnar payload for client-side filtering (keeps file size manageable)
slim_cols = ["Department", "Gender", "OverTime", "Attrition", "MonthlyIncome", "YearsAtCompany",
             "JobSatisfaction", "EnvironmentSatisfaction", "WorkLifeBalance", "JobLevel",
             "BusinessTravel", "Age", "JobRole", "DistanceFromHome"]
output["raw_sample"] = {
    "columns": slim_cols,
    "rows": df[slim_cols].values.tolist()
}

with open("dashboard_data.json", "w") as f:
    json.dump(output, f)

print("KPIs:", kpis)
print("Departments:", len(dept))
print("Done.")