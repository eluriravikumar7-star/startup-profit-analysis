# Startup Profit Analysis

Regression analysis of how **R&D**, **Administration** and **Marketing** spend affect the profit of 50 startups, with profit predictions and a Power BI dashboard. Datamites capstone project (PRDA-01).

![Dashboard](images/dashboard.png)

## Objective
- Measure how each type of spend relates to profit
- Build a regression model and check its fit
- Predict profit for two given spend profiles
- Check whether the startup's state matters
- Visualise the findings in Power BI and give recommendations

## Dataset
50 startups in New York, California and Florida (supplied with the project; database table `startup`). The analysis uses `data/startup_data.csv`.

| Column | Description |
|---|---|
| RD_Spend | Amount spent on research and development |
| Administration | Amount spent on administration |
| Marketing_Spend | Amount spent on marketing |
| State | New York, California or Florida |
| Profit | Profit made by the startup (target) |

Checks: 50 rows, 5 columns, no missing values, no duplicate rows.

## Method
- Multiple linear regression (OLS) with Profit as the target
- State one-hot encoded, California as the base state
- A second model on the three spend columns is used for the predictions, because the two input rows have no State
- Tools: Python (pandas, statsmodels, scikit-learn, matplotlib) and Power BI

## Results
Model fit: **R-squared 0.951**, adjusted R-squared 0.945, F = 169.9 (p = 1.34e-27), n = 50.

| Variable | Coefficient | p-value | Reading |
|---|---|---|---|
| R&D Spend | 0.806 | < 0.001 | Significant driver |
| Administration | -0.027 | 0.608 | Not significant |
| Marketing Spend | 0.027 | 0.123 | Not significant |
| State: Florida | 198.8 | 0.953 | Not significant |
| State: New York | -41.9 | 0.990 | Not significant |

**Predicted profit** (spend-only model)

| R&D Spend | Administration | Marketing Spend | Predicted profit |
|---|---|---|---|
| 21,892.92 | 81,910.77 | 164,270.70 | 70,037.90 |
| 23,940.93 | 96,489.63 | 137,001.10 | 70,554.57 |

![R&D vs profit](images/rd_vs_profit.png)

## Key insights
1. **R&D drives profit.** Correlation 0.97; average profit rises from about 70.7K (low R&D) to 157.2K (high R&D).
2. **Administration adds no measurable return** (p = 0.61).
3. **Marketing overlaps with R&D.** It looks useful alone (r = 0.75) but is not significant once R&D is in the model.
4. **State is not a meaningful factor.** Florida averages highest, but the differences are not significant.

## Recommendations
- Prioritise R&D spend
- Review administration spend for savings
- Test marketing before scaling it
- Use one strategy across states
- Collect more data (more startups, time periods, company age, size, sector)

## Limitations
Only 50 startups; results show association, not cause; R&D and Marketing are correlated; no held-out test set; the data has no time period or currency.

## Repository structure
```
startup-profit-analysis/
├── data/startup_data.csv
├── profit_analysis.py        # analysis: checks, regression, predictions, plots
├── docs/                     # report (PDF, Word) and presentation (PPTX)
├── images/                   # charts and dashboard screenshot
├── dashboard/                # Power BI file (.pbix), if added
├── requirements.txt
└── .env.example
```

## How to run
```bash
git clone https://github.com/<your-username>/startup-profit-analysis.git
cd startup-profit-analysis
pip install -r requirements.txt
python profit_analysis.py
```

### Loading from the project database (optional)
Keep credentials in environment variables (see `.env.example`). Never commit them.
```python
import os
import pandas as pd
from sqlalchemy import create_engine
from sqlalchemy.engine import URL   # pip install sqlalchemy pymysql

url = URL.create("mysql+pymysql", username=os.environ["DB_USER"], password=os.environ["DB_PASS"],
                 host="<host>", database="project_profit_analysis")
df = pd.read_sql("SELECT * FROM startup", create_engine(url))
```

## Author
Ravi Kumar Eluri
