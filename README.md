# 🛍️ Retail Business Analytics

An end-to-end Data Analytics project that analyzes retail sales performance using **Python, SQL, SQLite, and Power BI**. The project covers the complete analytics workflow, including data cleaning, exploratory data analysis (EDA), SQL-based business analysis, and interactive dashboard development.

---

# 📖 Project Overview

Retail businesses generate large volumes of sales data every day. This project aims to transform raw retail transaction data into meaningful business insights by analyzing sales, profit, customer behavior, and regional performance.

The project demonstrates how a Data Analyst can use Python for data preprocessing, SQL for business queries, and Power BI for building interactive dashboards.

---

# 🎯 Objectives

* Clean and preprocess raw retail sales data.
* Perform Exploratory Data Analysis (EDA).
* Create additional business-related features.
* Store cleaned data in an SQLite database.
* Perform business analysis using SQL queries.
* Develop an interactive Power BI dashboard.
* Generate actionable business insights.

---

# 📂 Dataset

**Dataset:** Sample Superstore Dataset

The dataset contains information about:

* Orders
* Customers
* Products
* Categories
* Sales
* Profit
* Discount
* Shipping
* Region
* Customer Segment

---

# 🛠️ Tools & Technologies

* Python
* Pandas
* NumPy
* Matplotlib
* SQLite
* SQL
* Power BI
* Git
* GitHub

---

# 📁 Project Structure

```text
Retail-Business-Analytics/
│
├── Dashboard/
│   └── Retail Business Analytics Dashboard.pbix
│
├── Data/
│   ├── Raw/
│   │   └── Sample - Superstore.xls
│   │
│   └── Processed/
│       └── orders_clean.csv
│
├── images/
│   └── dashboard.png
│
│
├── sql/
│   └── business_queries.sql
│
├── src/
│   ├── load_data.py
│   ├── data_cleaning.py
│   ├── analysis.py
│   └── visualizations/
│       ├── visualization_01.py
│       ├── visualization_02.py
│       ├── visualization_03.py
│       ├── visualization_04.py
│       ├── visualization_05.py
│       ├── visualization_06.py
│       ├── visualization_07.py
│       ├── visualization_08.py
│       ├── visualization_09.py
│       ├── visualization_10.py
│       └── visualization_11.py
│
├── retail_business.db
├── README.md
├── requirements.txt
└── .gitignore
```

---

# 🔄 Project Workflow

### 1. Data Collection

* Loaded the Sample Superstore dataset.

### 2. Data Cleaning

* Checked missing values
* Removed duplicates
* Converted date columns
* Corrected data types

### 3. Feature Engineering

Created additional columns:

* Year
* Month
* Month Name
* Quarter
* Shipping Days

### 4. Exploratory Data Analysis (EDA)

Performed analysis to identify:

* Sales trends
* Profit trends
* Category performance
* Regional performance
* Customer insights
* Shipping analysis

### 5. SQL Analysis

Imported the cleaned dataset into SQLite and performed business analysis using SQL queries.

Examples include:

* Total Sales
* Total Profit
* Sales by Category
* Profit by Category
* Sales by Region
* Top Customers
* Top Products
* Average Sales
* Biggest Loss
* Highest Profit

### 6. Power BI Dashboard

Created an interactive dashboard with:

* KPI Cards
* Monthly Sales Trend
* Sales by Category
* Sales by Region
* Sales by Customer Segment
* Orders by Shipping Mode
* Interactive Filters (Year, Region, Category)

---

# 📊 Dashboard Preview

![Retail Business Analytics Dashboard](images/dashboard.png)

---

# 📈 Key Business Insights

* **Total Sales:** ₹2.30M
* **Total Profit:** ₹286.40K
* **Profit Margin:** 12.47%
* **Total Orders:** 5,009
* **Unique Customers:** 793
* Technology generated the highest overall profit.
* West region achieved the highest sales.
* Furniture generated high sales but comparatively lower profit.
* Office Supplies delivered consistent profitability.
* **1,871** orders resulted in losses, indicating opportunities to review pricing and discount strategies.

---

# 📌 SQL Business Queries

The project includes SQL queries to analyze:

* Sales Performance
* Profit Analysis
* Customer Analysis
* Product Analysis
* Regional Analysis
* Category-wise Analysis
* Top Selling Products
* Top Customers

The SQL queries are available in:

```text
sql/business_queries.sql
```

---

# 🚀 How to Run the Project

### 1. Clone the repository

```bash
git clone https://github.com/Abhilasha-git/Retail-Business-Analytics.git
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Run Python scripts

Execute the scripts from the `src` folder to clean and analyze the data.

### 4. SQL Analysis

Open the SQLite database and execute:

```sql
.read sql/business_queries.sql
```

### 5. Open Power BI Dashboard

Open:

```text
Dashboard/Retail Business Analytics Dashboard.pbix
```

to explore the interactive dashboard.

---

# 📌 Future Improvements

* Integrate the Returns and People datasets for multi-table analysis.
* Add advanced DAX measures.
* Build sales forecasting models.
* Publish the dashboard using Power BI Service.
* Automate data refresh.

---

# 👩‍💻 Author

**Abhilasha**

Aspiring Data Analyst

### Skills Demonstrated

* Python
* Data Cleaning
* Exploratory Data Analysis (EDA)
* SQL
* SQLite
* Power BI
* Data Visualization
* Dashboard Development
* Business Analytics
* Git & GitHub
