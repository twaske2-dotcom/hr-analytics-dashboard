# HR ANALYTICS DASHBOARD
## Employee Attrition and Workforce Insights

---

## 1. Project Overview

HR Analytics Dashboard is a complete HR analytics project that studies **employee attrition** (employees leaving the company) and finds the main reasons behind it.

The project includes a **1,500-employee dataset**, a full **Python analysis notebook** (data cleaning → KPIs → attrition drivers → recommendations), and an **interactive Plotly dashboard** that can be filtered by department, gender and overtime.

> **Note on the data:** The dataset is **synthetic**. It was generated with realistic HR patterns and is not taken from any real company, so it is safe to share publicly.

---

## 2. Project Features

### A. Analysis Notebook

- Data Overview and Cleaning
- Headline Workforce KPIs
- Attrition by Department and Job Role
- Attrition Drivers (Overtime, Job Satisfaction, Work-Life Balance, Tenure)
- Compensation Analysis by Job Level
- Correlation Analysis
- Key Findings and Recommendations

### B. Interactive Dashboard

- KPI Cards (Headcount, Attrition Rate, Employees Left, Avg Income, Avg Tenure, Overtime Rate)
- Attrition Rate by Department
- Headcount and Attrition by Tenure
- Overtime vs Attrition
- Job Satisfaction vs Attrition
- Work-Life Balance vs Attrition
- Age Distribution
- Average Income by Job Level
- Highest Attrition-Risk Roles Table
- Filters: Department, Gender, Overtime
- Single HTML File – opens in any browser, no installation needed

### C. Data Tools

- Dataset Generator Script
- Metrics Builder Script

---

## 3. Technology Stack

### Analysis

- Python 3
- Pandas
- NumPy
- Matplotlib / Seaborn
- Jupyter Notebook

### Dashboard

- HTML5
- CSS3
- JavaScript
- Plotly.js

### Development Tools

- Jupyter
- Visual Studio Code
- Git
- GitHub

---

## 4. Project Architecture

```text
            generate_data.py
                   |
                   v
         HR_Employee_Data.csv
           (1,500 employees)
                   |
       +-----------+-----------+
       |                       |
       v                       v
 HR_Analytics_Notebook    build_metrics.py
 (Analysis, KPIs,               |
  Drivers, Findings)            v
                        dashboard_data.json
                                |
                                v
                  HR_Analytics_Dashboard.html
                  (Plotly charts + filters)
```

---

## 5. Complete Project Structure

```text
hr-analytics-dashboard/
│
├── build_metrics.py
├── dashboard_data.json
├── generate_data.py
├── HR_Analytics_Dashboard.html
├── HR_Analytics_Notebook.ipynb
├── HR_Employee_Data.csv
├── README.md
└── screenshots/
    └── dashboard_full.jpg
```

---

## 6. Dataset Description

| Property | Value |
|---|---:|
| Records | 1,500 employees |
| Attributes | 26 |
| Target variable | `Attrition` (Yes / No) |

### Main Attributes

Age, Gender, Department, Job Role, Job Level, Monthly Income, Hire Date, Years at Company, Years in Current Role, Years Since Last Promotion, Distance from Home, Education, Marital Status, Business Travel, **OverTime**, **Job Satisfaction**, Environment Satisfaction, **Work-Life Balance**, Performance Rating, Training Times, Number of Companies Worked, Stock Option Level and **Attrition**.

---

## 7. Prerequisites

- Python 3.9 or higher
- Jupyter Notebook
- A web browser (for the dashboard)

```bash
pip install pandas numpy matplotlib seaborn jupyter
```

---

## 8. Setup and Run

### Step 1: Clone the Repository

```bash
git clone https://github.com/twaske2-dotcom/hr-analytics-dashboard.git
cd hr-analytics-dashboard
```

### Step 2: Open the Dashboard

Open `HR_Analytics_Dashboard.html` in any browser. All data is embedded in the file.

### Step 3: Run the Notebook

```bash
jupyter notebook HR_Analytics_Notebook.ipynb
```

### Step 4: Regenerate the Dataset (Optional)

```bash
python generate_data.py
python build_metrics.py
```

---

## 9. Key Workforce KPIs

| KPI | Value |
|---|---:|
| Headcount | 1,500 |
| Attrition Rate | 25.1% |
| Employees Left | 376 |
| Avg Monthly Income | $4,355 |
| Avg Tenure | 4.2 years |
| Overtime Rate | 29.7% |

---

## 10. Key Findings

### Overtime is the strongest driver

| OverTime | Attrition Rate |
|---|---:|
| No | 19.7% |
| Yes | 37.8% |

### Low job satisfaction increases attrition

| Job Satisfaction | Attrition Rate |
|---|---:|
| 1 (Low) | 36.0% |
| 2 | 28.4% |
| 3 | 22.6% |
| 4 (High) | 22.4% |

### New hires are the highest risk group

| Years at Company | Attrition Rate |
|---|---:|
| 0–1 | 35.4% |
| 2–3 | 20.7% |
| 4–6 | 19.5% |
| 7–10 | 17.4% |
| 10+ | 25.0% |

### Attrition by department

Finance has the highest attrition (30.2%) and Marketing the lowest (13.4%).

---

## 11. Recommendations

- **Control overtime** – review workload and staffing in teams with high overtime.
- **Improve job satisfaction and work-life balance** – regular engagement surveys and flexible work options.
- **Strengthen onboarding** – focus on the first year, where attrition is highest.
- **Prioritise high-risk roles and departments** – start retention interviews with Finance and the roles listed in the dashboard.

---

## 12. Output Screenshots

### Interactive Dashboard

![HR Analytics Dashboard](screenshots/dashboard_full.jpg)

---

## 13. Future Enhancements

- Attrition Prediction Model (Logistic Regression / Random Forest)
- Individual Employee Risk Score
- Live Streamlit or Dash App with Server-Side Filters
- Power BI Version of the Dashboard
- Real Company Data (with personal information removed)

---

## 14. Conclusion

This project shows a complete HR analytics workflow, from raw employee data to KPIs, attrition drivers, clear recommendations and an interactive dashboard.

The analysis finds that overtime, low job satisfaction and the first year of employment are the main drivers of attrition, giving HR teams clear areas to act on.

---

## Author

**Tejas Sunil Waske** – MCA, Jain University, Bangalore

---

**END OF README**
