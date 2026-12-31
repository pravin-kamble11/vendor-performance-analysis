# vendor-performance-analysis
Retail inventory and vendor performance analysis using Python, SQL (SQLite), and Power BI to evaluate sales, purchasing patterns, profitability, and inventory performance.


# Vendor Performance Analysis – Retail Inventory & Sales

An end-to-end data analytics project focused on evaluating vendor performance, purchasing patterns, brand profitability, and inventory efficiency using Python, SQL, and Power BI.

## Project Overview

Effective vendor and inventory management plays an important role in controlling purchasing costs and improving business profitability.

This project analyzes retail inventory, purchasing, sales, pricing, and vendor data to identify purchasing trends, evaluate vendor contributions, investigate brand performance, and uncover potential inventory management opportunities.

The analysis combines Python-based data processing, SQL-based data transformation, exploratory data analysis, statistical testing, and interactive Power BI visualizations.

## Business Objectives

The primary objectives of this project are:

- Identify underperforming brands with low sales but high profit margins that may benefit from promotional or pricing strategies.
- Identify the top vendors contributing to purchasing expenditure and gross profit.
- Analyze the relationship between bulk purchasing quantities and average unit purchase prices.
- Evaluate vendor and brand profitability.
- Estimate the value of purchased inventory that remains unsold.
- Identify opportunities to improve purchasing and inventory management decisions.

## Tools & Technologies

| Technology | Purpose |
|---|---|
| Python | Data processing and analysis |
| Pandas | Data manipulation and cleaning |
| NumPy | Numerical calculations |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| SQL | Data transformation and aggregation |
| SQLite | Database management |
| SQLAlchemy | Database connectivity and data ingestion |
| Jupyter Notebook | Exploratory data analysis |
| Power BI | Interactive dashboard development |
| SciPy | Statistical hypothesis testing |

## Dataset Overview

The project uses six datasets containing retail inventory and transaction information.

| Dataset | Description |
|---|---|
| Begin Inventory | Opening inventory information |
| End Inventory | Closing inventory information |
| Purchases | Purchase transaction records |
| Purchase Prices | Brand-level purchase pricing information |
| Sales | Sales transaction records |
| Vendor Invoice | Vendor invoice and freight information |

**Dataset size:** More than 15.6 million records across six datasets.

*Note: The original CSV datasets and SQLite database are not included in this repository because of their size.*

## Project Workflow

### 1. Data Ingestion & Database Creation

- Loaded six CSV datasets into an SQLite database using Python and SQLAlchemy.
- Implemented chunk-based ingestion using Pandas to handle large datasets efficiently.
- Processed more than 15.6 million records.
- Used logging to track the data ingestion process.

### 2. Data Preparation & SQL Analysis

- Explored database tables and examined the available data.
- Combined purchasing, sales, inventory, pricing, and vendor information.
- Used SQL joins, Common Table Expressions (CTEs), and aggregations to consolidate the datasets.
- Created a vendor-brand summary table containing aggregated sales and purchasing information.
- Calculated additional analytical metrics, including:
  - Gross Profit
  - Profit Margin
  - Stock Turnover Ratio
  - Sales-to-Purchase Ratio

### 3. Exploratory Data Analysis

Performed exploratory analysis using Python and Pandas to investigate:

- Vendor contribution to total purchasing expenditure.
- Brand-level sales and profitability.
- Purchasing quantity and average unit purchase price.
- Unsold inventory value.
- Differences in profitability between high-sales and low-sales groups.

Statistical hypothesis testing was also performed to examine whether the calculated profit margins differed between high-sales and low-sales groups.

### 4. Power BI Dashboard

Developed an interactive Power BI dashboard to analyze vendor and brand performance.

The dashboard focuses on:

- Key sales and purchasing indicators.
- Vendor contribution and performance.
- Brand-level profitability.
- Purchasing and inventory-related metrics.
- Comparative performance analysis.

## Key Business Insights

The exploratory analysis produced the following findings:

**1. Vendor Concentration**

The top 10 vendors accounted for approximately **65.69% of total purchase value** in the filtered analysis, indicating significant purchasing concentration among a relatively small group of vendors.

**2. Underperforming Brands**

Identified **198 brands** with low sales and high profit margins using percentile-based thresholds. These brands may be candidates for further promotional and pricing evaluation.

**3. Bulk Purchasing Analysis**

The average unit purchase price decreased across the analyzed purchasing quantity groups:

| Purchase Quantity Group | Average Unit Price |
|---|---:|
| Small | $39.07 |
| Medium | $15.49 |
| Large | $10.78 |

This indicates an association between larger purchasing quantities and lower average unit prices in the analyzed data.

**4. Unsold Inventory**

The analysis estimated approximately **$2.71 million in purchased inventory value remained unsold**, highlighting a potential opportunity to review purchasing and inventory management practices.

**5. Profitability Comparison**

The average calculated profit margins differed between the two sales groups:

| Sales Group | Average Profit Margin |
|---|---:|
| High-Sales Group | 31.18% |
| Low-Sales Group | 41.57% |

The low-sales group showed a higher average calculated profit margin than the high-sales group.

*Note: These findings are based on the project's analytical calculations and filtering conditions. They should not be interpreted as audited financial results or proof of causation.*

## Dashboard Preview

![Vendor Performance Dashboard]([images/dashboard_screenshot.png](https://github.com/pravin-kamble11/vendor-performance-analysis/blob/main/images/dashboard.png))

*Interactive Power BI dashboard available in the `dashboard` folder.*

## Repository Structure

```text
vendor-performance-analysis/
│
├── dashboard/
│   └── Vendor Performance Dashboard.pbix
│
├── images/
│   └── dashboard_screenshot.png
│
├── notebooks/
│   ├── Exploratory Data Analysis.ipynb
│   └── Vendor Performance Analysis.ipynb
│
├── scripts/
│   ├── ingestion_db.py
│   └── get_vendor_summary.py
│
├── .gitignore
├── README.md
└── requirements.txt
```

## How to Run the Project

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/vendor-performance-analysis.git
```

Replace `YOUR_USERNAME` with your GitHub username.

### 2. Navigate to the Project Directory

```bash
cd vendor-performance-analysis
```

### 3. Install Required Libraries

```bash
pip install -r requirements.txt
```

### 4. Add the Datasets

Place the six original CSV datasets inside a folder named `data` in the project root directory.

The raw datasets are not included in this repository.

### 5. Run Data Ingestion

```bash
python scripts/ingestion_db.py
```

This loads the CSV datasets into the SQLite database.

### 6. Generate the Vendor Summary

```bash
python scripts/get_vendor_summary.py
```

This generates the consolidated vendor-brand summary table.

### 7. Explore the Notebooks

Open the notebooks in Jupyter Notebook to review the data preparation, exploratory analysis, statistical testing, and findings.

### 8. Open the Power BI Dashboard

Open the `.pbix` file in Power BI Desktop.

You may need to update the data source connection to your local SQLite database before refreshing the dashboard.

## Methodology & Limitations

The following points are important when interpreting the results:

- Gross Profit is calculated as Total Sales Dollars minus Total Purchase Dollars. This is a project-specific proxy and does not necessarily represent conventional accounting gross profit based on cost of goods sold.
- Profit Margin is calculated using this estimated gross profit measure.
- Stock Turnover is calculated as sales quantity divided by purchase quantity. It is not the conventional inventory turnover calculation.
- The bulk purchasing analysis identifies an association between quantity and average unit price; it does not establish causation.
- Some exploratory analyses exclude zero-sales and loss-making records. Therefore, their findings do not represent the complete dataset.
- Vendor and brand-level calculations depend on the aggregation and joining logic used during data preparation.

## Author

**Pravin Kamble**

B.Tech – Computer Science & Engineering

Interested in Data Analytics, Business Intelligence, and Data-Driven Decision Making.
