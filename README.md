# Bootcamp Projects

Five data analysis and prediction projects, listed in the order they appear on the project landing page ([site/index.html](site/index.html)). Each project has an interactive dashboard, the Jupyter notebook (also exported as HTML), the dataset, and a zip of the original submission.

## Quick links

| # | Project | Dashboard | Notebook (HTML) | Notebook (.ipynb) | Data | Zip |
|---|---------|-----------|-----------------|-------------------|------|-----|
| 1 | Capstone 1: Bright Automotive Prediction | [Dashboard](site/capstone-1/dashboard.html) | [View](site/capstone-1/index.html) | [ipynb](site/capstone-1/Bright_Automative_Prediction.ipynb) | [CSV](site/capstone-1/bright_automotive_company.csv) | [zip](Capstone_Project_1.zip) |
| 2 | Capstone 2: Airline Delay Cause | [Dashboard](site/capstone-2/dashboard.html) | [View](site/capstone-2/index.html) | [ipynb](site/capstone-2/Airline_Delay_Cause.ipynb) | [CSV](site/capstone-2/Airline_Delay_Cause.csv) | [zip](Capstone_project_2.zip) |
| 3 | Labour Earning Prediction | [Dashboard](site/labour-earning/dashboard.html) | [View](site/labour-earning/index.html) | [ipynb](site/labour-earning/LabourTrainingEvaluation.ipynb) | [CSV](site/labour-earning/LabourTrainingEvaluationData.csv) | [zip](Labour_Earning_Prediction.zip) |
| 4 | Viva Credit Analysis | [Dashboard](site/viva-credit/dashboard.html) | [View](site/viva-credit/index.html) | [ipynb](site/viva-credit/Viva_credit_analysis.ipynb) | [CSV](site/viva-credit/viva_credit.csv) | [zip](Viva_credit.zip) |
| 5 | Zomato Country Analysis | [Dashboard](site/zomato/dashboard.html) | [View](site/zomato/index.html) | [ipynb](site/zomato/ZomatoCountry.ipynb) | [CSV](site/zomato/zomato.csv) | [zip](Zomato.zip) |

Landing page for all projects: [site/index.html](site/index.html)

---

## 1. Capstone 1: Bright Automotive Prediction

**Question:** Does salary predict the car a customer buys?

- **Goal:** Profile buyers, look at the makes they choose, and estimate the price of the car a customer is likely to buy.
- **Data:** [bright_automotive_company.csv](site/capstone-1/bright_automotive_company.csv), about 1,581 rows with Age, Gender, Profession, Marital_status, Education, No_of_Dependents, Personal_loan, House_loan, Partner_working, Salary, Partner_salary, Total_salary, Price and Make.
- **Method:** EDA with seaborn, MinMax scaling, and a Linear Regression price model evaluated with R² and MSE.
- **Links:** [Dashboard](site/capstone-1/dashboard.html) · [Notebook HTML](site/capstone-1/index.html) · [Notebook](site/capstone-1/Bright_Automative_Prediction.ipynb) · [Data](site/capstone-1/bright_automotive_company.csv) · [Zip](Capstone_Project_1.zip)

## 2. Capstone 2: Airline Delay Cause

**Question:** Why are US flights delayed?

- **Goal:** Analyse delay causes (carrier, weather, NAS, security, late aircraft), and compare carriers, airports and trends over time.
- **Data:** [Airline_Delay_Cause.csv](site/capstone-2/Airline_Delay_Cause.csv), about 171,666 rows by carrier and airport per month, with arrival counts, delayed/cancelled/diverted flights and delay minutes by cause.
- **Method:** Missing-value handling, duplicate removal, IQR outlier removal, StandardScaler and LabelEncoder, then Linear Regression evaluated with R² and MSE.
- **Links:** [Dashboard](site/capstone-2/dashboard.html) · [Notebook HTML](site/capstone-2/index.html) · [Notebook](site/capstone-2/Airline_Delay_Cause.ipynb) · [Data](site/capstone-2/Airline_Delay_Cause.csv) · [Zip](Capstone_project_2.zip)

## 3. Labour Earning Prediction

**Question:** How do education, age, race and marital status relate to a worker's earnings?

- **Goal:** Explore and predict worker earnings across 1974, 1975 and 1978.
- **Data:** [LabourTrainingEvaluationData.csv](site/labour-earning/LabourTrainingEvaluationData.csv), about 15,992 rows with Age, Education, Race, Hisp, MaritalStatus, Nodeg, Earnings_1974, Earnings_1975 and Earnings_1978.
- **Method:** Train/test split and a Decision Tree classifier.
- **Links:** [Dashboard](site/labour-earning/dashboard.html) · [Notebook HTML](site/labour-earning/index.html) · [Notebook](site/labour-earning/LabourTrainingEvaluation.ipynb) · [Data](site/labour-earning/LabourTrainingEvaluationData.csv) · [Zip](Labour_Earning_Prediction.zip)

## 4. Viva Credit Analysis

**Question:** Who defaults on credit card payments, and which model finds them best?

- **Goal:** Identify the drivers of next-month default and compare classifiers.
- **Data:** [viva_credit.csv](site/viva-credit/viva_credit.csv), 30,000 customers with credit limit, demographics, six months of repayment status (PAY_*), bill amounts (BILL_AMT*), payments (PAY_AMT*) and the target `default.payment.next.month`.
- **Method:** Duplicate removal, summary statistics, IQR outlier capping, categorical encoding, then Logistic Regression and Random Forest compared with classification report, confusion matrix and ROC AUC.
- **Links:** [Dashboard](site/viva-credit/dashboard.html) · [Notebook HTML](site/viva-credit/index.html) · [Notebook](site/viva-credit/Viva_credit_analysis.ipynb) · [Data](site/viva-credit/viva_credit.csv) · [Zip](Viva_credit.zip)

## 5. Zomato Country Analysis

**Question:** What do the top restaurants, cuisines, ratings and prices look like across cities and countries?

- **Goal:** Compare restaurant share by city, popular cuisines (overall and in India), ratings and price ranges.
- **Data:** [zomato.csv](site/zomato/zomato.csv) (about 9,551 restaurants), [Country-Code.xlsx](site/zomato/Country-Code.xlsx) (country lookup) and the merged file [Merge Data.csv](site/zomato/Merge%20Data.csv) (restaurants with a Country column).
- **Method:** Merge restaurant data with country codes, then seaborn/matplotlib charts of top cities and cuisines.
- **Links:** [Dashboard](site/zomato/dashboard.html) · [Notebook HTML](site/zomato/index.html) · [Notebook](site/zomato/ZomatoCountry.ipynb) · [Data](site/zomato/zomato.csv) · [Merged data](site/zomato/Merge%20Data.csv) · [Country codes](site/zomato/Country-Code.xlsx) · [Zip](Zomato.zip)

---

## Repository layout

```
BOOTCAMP FILE/
├── README.md
├── *.zip                  original project submissions
├── site/                  published site (GitHub Pages ready, see .nojekyll)
│   ├── index.html         landing page
│   ├── assets/            shared style.css and app.js
│   └── <project>/         dashboard.html, notebook index.html, .ipynb, data
└── _dashboard_src/        build_data.py, assemble.py and templates that generate the dashboards
```

## Running locally

Open [site/index.html](site/index.html) in a browser. All links are relative, so they work from a local folder or any static host. To rerun the analysis, open the `.ipynb` files in Jupyter with pandas, numpy, matplotlib, seaborn and scikit-learn installed.
