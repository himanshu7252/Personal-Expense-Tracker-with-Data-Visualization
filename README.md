# Personal Expense Tracker with Data Visualization

A complete Python project to track, analyze, and visualize expenses using synthetic or manual CSV data. This project is designed as an industry-oriented portfolio project for students targeting Python, Data Analyst, Business Analyst, Automation, and Finance-related roles.

## 1) Project Overview

A Personal Expense Tracker is a system that stores daily spending records and transforms them into actionable financial insights.

### What problem does it solve?
- People spend money daily but often do not know where money goes.
- Manual budgeting without data usually fails due to lack of visibility.
- Expense tracking enables informed decisions instead of guesswork.

### Who can use it?
- Students: control allowance and avoid overspending.
- Employees: monitor monthly lifestyle costs.
- Families: track household budgets.
- Freelancers: separate personal and work-related expenses.
- Small businesses: monitor operational spending patterns.

### Simple explanation
You enter expenses (date, category, amount, payment method, note), and Python tells you where most money is spent, monthly trends, and possible savings.

### Technical explanation
The project uses a data pipeline:
1. Data ingestion from CSV
2. Data cleaning and type conversion
3. Groupby aggregations (category, month, payment method)
4. Derived metrics (top category, average daily spend, savings estimate)
5. Data visualization with Matplotlib and Seaborn
6. Report export as CSV and text

## 2) Tech Stack Options

### Option A (Easy)
- Tools: Python, CSV, Pandas, Matplotlib, datetime
- Difficulty: Beginner
- Output: Basic analysis and static charts

### Option B (Intermediate) - Recommended for Students
- Tools: Python, Pandas, NumPy, Matplotlib, Seaborn, CSV, datetime
- Difficulty: Beginner to Intermediate
- Output: Clean pipeline, multiple analytics views, portfolio-ready visuals, summary reports

### Option C (Advanced)
- Tools: Option B + Streamlit dashboard + SQLite + scheduling automation
- Difficulty: Intermediate to Advanced
- Output: Interactive dashboard and app-like project experience

## 3) Architecture

### Text architecture diagram

```text
Expense Entry (manual/synthetic CSV)
        |
        v
Data Storage (data/expenses.csv)
        |
        v
Data Loading + Cleaning (src/data_loader.py)
        |
        v
Analysis Engine (src/analyzer.py)
  |        |         |
  |        |         +--> Payment Method Analysis
  |        +------------> Monthly Trend Analysis
  +---------------------> Category-wise Analysis
        |
        v
Visualization Engine (src/visualizer.py)
        |
        v
Reports + Insights (outputs/*.csv, reports/final_summary_report.txt)
```

### Data flow
Expense data entry -> storage -> cleaning -> category analysis -> monthly analysis -> visualizations -> report generation.

## 4) Phase-wise Implementation Plan

1. Phase 1: Setup
- What: Install Python, create virtual environment, install dependencies.
- Why: Stable and reproducible setup.
- Output: Runnable local environment.
- Mistake: Skipping virtual environment.

2. Phase 2: Folder creation
- What: Create data, src, outputs, reports, docs.
- Why: Project organization and scalability.
- Output: Clean repo structure.
- Mistake: Keeping everything in one file/folder.

3. Phase 3: Expense CSV creation
- What: Create synthetic or manual CSV records.
- Why: Input source for analysis.
- Output: data/expenses.csv.
- Mistake: Inconsistent column names.

4. Phase 4: Data loading
- What: Read CSV via Pandas.
- Why: Convert raw records to DataFrame.
- Output: Raw DataFrame.
- Mistake: Not validating required columns.

5. Phase 5: Data cleaning
- What: Convert date and amount, remove invalid rows.
- Why: Ensure reliable calculations.
- Output: Clean DataFrame.
- Mistake: Not handling invalid date/amount values.

6. Phase 6: Category analysis
- What: Group by category and sum amounts.
- Why: Identify spending distribution.
- Output: Category summary table.
- Mistake: Forgetting to sort by amount.

7. Phase 7: Monthly trend analysis
- What: Group by month.
- Why: Understand trend across months.
- Output: Monthly summary table.
- Mistake: Grouping by date instead of month.

8. Phase 8: Visualization
- What: Generate bar, line, pie, and daily trend charts.
- Why: Visual communication of insights.
- Output: PNG charts in outputs/charts.
- Mistake: Not rotating labels for readability.

9. Phase 9: Report generation
- What: Save CSV summaries and text report.
- Why: Documentation and sharing.
- Output: outputs/*.csv, reports/*.txt.
- Mistake: Printing only to terminal, not saving outputs.

10. Phase 10: GitHub upload
- What: Commit code, docs, charts, and reports.
- Why: Portfolio proof and collaboration.
- Output: Public project repository.
- Mistake: Pushing without README/screenshots.

## 5) Folder Structure

```text
Personal-Expense-Tracker-with-Data-Visualization/
|
|-- data/           # Input CSV files
|-- notebooks/      # Optional exploratory notebooks
|-- src/            # Modular project source code
|-- outputs/        # Generated CSV summaries and chart images
|-- images/         # Screenshots for README/GitHub proof
|-- reports/        # Final text reports
|-- docs/           # Additional project and interview docs
|-- README.md       # Project documentation
|-- requirements.txt
|-- .gitignore
|-- main.py         # Project entry point
```

## 6) Installation Guide

### Windows
```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

### Modern frontend dashboard
```bash
streamlit run app.py
```

This opens a browser-based dashboard with filters, summary cards, and a cleaner modern layout.

### macOS/Linux
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python3 main.py
```

## 7) Features Implemented
- Synthetic expense dataset generation
- CSV loading and cleaning
- Date conversion and validation
- Category-wise analysis
- Monthly spending analysis
- Payment method analysis
- Highest spending category
- Average daily spending
- Estimated savings summary
- Chart generation (bar, line, pie, daily trend)
- Report export to CSV and text

## 8) Virtual Simulation Guide
- Expenses are generated or manually entered in CSV.
- Categories represent realistic personal finance buckets.
- Groupby aggregations mimic a real expense engine.
- Monthly and daily trends expose spending patterns.
- Top category and savings estimate help detect overspending.
- Charts and reports represent a practical portfolio artifact.

## 9) How to Run and Expected Outputs

Run:
```bash
python main.py
```

Expected artifacts:
- data/expenses.csv
- outputs/category_summary.csv
- outputs/monthly_summary.csv
- outputs/payment_summary.csv
- outputs/daily_summary.csv
- outputs/charts/category_wise_bar_chart.png
- outputs/charts/monthly_spending_line_chart.png
- outputs/charts/payment_method_pie_chart.png
- outputs/charts/daily_spending_trend_chart.png
- reports/final_summary_report.txt

## 10) GitHub Upload Steps

```bash
git init
git add .
git commit -m "Initial commit: personal expense tracker with analysis and visualization"
git branch -M main
git remote add origin https://github.com/<your-username>/personal-expense-tracker-visualization.git
git push -u origin main
```

Recommended repository name:
- personal-expense-tracker-visualization

Recommended description:
- Industry-oriented Python project for expense tracking, financial analysis, and data visualization using synthetic CSV data.

Recommended tags:
- python, pandas, numpy, matplotlib, seaborn, data-analysis, finance, visualization, portfolio-project

## 11) Proof Building Strategy (6 Days)

Day 1:
- Work: setup + project scaffold
- Commit: "Setup project structure and environment"
- Screenshot: folder structure

Day 2:
- Work: synthetic dataset generation
- Commit: "Add synthetic expense data generator"
- Screenshot: CSV preview

Day 3:
- Work: cleaning + core analysis
- Commit: "Implement cleaning and expense analytics"
- Screenshot: terminal insights

Day 4:
- Work: category + payment visualizations
- Commit: "Add category and payment method charts"
- Screenshot: bar and pie chart

Day 5:
- Work: monthly + daily trend charts
- Commit: "Add monthly and daily spending trend visualizations"
- Screenshot: line charts

Day 6:
- Work: report generation + final README polish
- Commit: "Add report generation and complete documentation"
- Screenshot: final report and GitHub repo

## 12) Screenshots Checklist
- Project folder structure
- Expense dataset preview
- Terminal execution output
- Category-wise bar chart
- Monthly spending line chart
- Payment method pie chart
- Daily spending trend chart
- Final summary report
- GitHub repository preview

## 13) Learning Outcomes
- Build end-to-end Python data projects
- Practice data cleaning and aggregation workflows
- Design visual narratives using charts
- Generate reports and portfolio-ready artifacts
- Explain business insights from technical outputs
