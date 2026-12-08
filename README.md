# Bootcamp Projects

Five data analysis and prediction projects, listed in the order they appear on the project landing page. Each project has an interactive dashboard, the Jupyter notebook (also exported as HTML), the dataset, and a zip of the original submission.

**Tools used:** Python, Jupyter Notebook, pandas, numpy, matplotlib, seaborn, scikit-learn.

## About the Project

This repository is a collection of five data analysis and prediction projects completed during the data science bootcamp. Each project follows the same workflow: load a real-world dataset, clean it, explore it with charts and statistics, build a machine learning model where it makes sense, and present the findings in an interactive dashboard.

| Project | Type | What it answers |
|---------|------|-----------------|
| Capstone 1: Bright Automotive Prediction | Regression | Does salary predict the car a customer buys? |
| Capstone 2: Airline Delay Cause | Regression and EDA | Why are US flights delayed? |
| Labour Earning Prediction | Classification | How do education, age, race and marital status relate to earnings? |
| Viva Credit Analysis | Classification | Who defaults on credit card payments? |
| Zomato Country Analysis | EDA | Which cities, cuisines and ratings lead across countries? |

**Skills shown:** data cleaning, outlier handling, exploratory data analysis, feature encoding and scaling, model building and evaluation, and dashboard presentation.

## Quick links

| # | Project |
|---|---------|
| 1 | Capstone 1: Bright Automotive Prediction |
| 2 | Capstone 2: Airline Delay Cause |
| 3 | Labour Earning Prediction |
| 4 | Viva Credit Analysis |
| 5 | Zomato Country Analysis |

Landing page for all projects: [https://muftihabib.github.io/Bootcmap_University-2025/](https://muftihabib.github.io/Bootcmap_University-2025/)

---

## 1. Capstone 1: Bright Automotive Prediction

**Question:** Does salary predict the car a customer buys?

- **Goal:** Profile buyers, look at the makes they choose, and estimate the price of the car a customer is likely to buy.
- **Data:** bright_automotive_company.csv, about 1,581 rows with Age, Gender, Profession, Marital_status, Education, No_of_Dependents, Personal_loan, House_loan, Partner_working, Salary, Partner_salary, Total_salary, Price and Make.
- **Method:** EDA with seaborn, MinMax scaling, and a Linear Regression price model evaluated with R² and MSE.
- **Link:** [Open project](https://muftihabib.github.io/Bootcmap_University-2025/capstone-1/dashboard.html)

## 2. Capstone 2: Airline Delay Cause

**Question:** Why are US flights delayed?

- **Goal:** Analyse delay causes (carrier, weather, NAS, security, late aircraft), and compare carriers, airports and trends over time.
- **Data:** Airline_Delay_Cause.csv, about 171,666 rows by carrier and airport per month, with arrival counts, delayed/cancelled/diverted flights and delay minutes by cause.
- **Method:** Missing-value handling, duplicate removal, IQR outlier removal, StandardScaler and LabelEncoder, then Linear Regression evaluated with R² and MSE.
- **Link:** [Open project](https://muftihabib.github.io/Bootcmap_University-2025/capstone-2/dashboard.html)

## 3. Labour Earning Prediction

**Question:** How do education, age, race and marital status relate to a worker's earnings?

- **Goal:** Explore and predict worker earnings across 1974, 1975 and 1978.
- **Data:** LabourTrainingEvaluationData.csv, about 15,992 rows with Age, Education, Race, Hisp, MaritalStatus, Nodeg, Earnings_1974, Earnings_1975 and Earnings_1978.
- **Method:** Train/test split and a Decision Tree classifier.
- **Link:** [Open project](https://muftihabib.github.io/Bootcmap_University-2025/labour-earning/dashboard.html)

## 4. Viva Credit Analysis

**Question:** Who defaults on credit card payments, and which model finds them best?

- **Goal:** Identify the drivers of next-month default and compare classifiers.
- **Data:** viva_credit.csv, 30,000 customers with credit limit, demographics, six months of repayment status (PAY_*), bill amounts (BILL_AMT*), payments (PAY_AMT*) and the target `default.payment.next.month`.
- **Method:** Duplicate removal, summary statistics, IQR outlier capping, categorical encoding, then Logistic Regression and Random Forest compared with classification report, confusion matrix and ROC AUC.
- **Link:** [Open project](https://muftihabib.github.io/Bootcmap_University-2025/viva-credit/dashboard.html)

## 5. Zomato Country Analysis

**Question:** What do the top restaurants, cuisines, ratings and prices look like across cities and countries?

- **Goal:** Compare restaurant share by city, popular cuisines (overall and in India), ratings and price ranges.
- **Data:** zomato.csv (about 9,551 restaurants), Country-Code.xlsx (country lookup) and the merged file Merge Data.csv (restaurants with a Country column).
- **Method:** Merge restaurant data with country codes, then seaborn/matplotlib charts of top cities and cuisines.
- **Link:** [Open project](https://muftihabib.github.io/Bootcmap_University-2025/zomato/dashboard.html)

---

## Repository layout

```
BOOTCAMP FILE/
├── README.md
├── *.zip                  original project submissions
├── docs/                  published site (GitHub Pages ready, see .nojekyll)
│   ├── index.html         landing page
│   ├── assets/            shared style.css and app.js
│   └── <project>/         dashboard.html, notebook index.html, .ipynb, data
└── _dashboard_src/        build_data.py, assemble.py and templates that generate the dashboards
```

## Running locally

To rerun the analysis, open the `.ipynb` files in Jupyter with pandas, numpy, matplotlib, seaborn and scikit-learn installed.
