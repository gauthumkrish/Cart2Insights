Cart2Insights — Decoding E-Commerce Performance

Cart2Insights is an e-commerce data analytics project. I developed this project to understand how data analytics can be used to study an e-commerce business, from order trends and revenue to delivery performance and customer reviews.

The project covers the complete data analytics workflow, starting with exploring and cleaning raw datasets, followed by storing the processed data in MySQL, performing analysis using Python, and presenting the findings through an interactive Streamlit dashboard.

## Dashboard Preview

The Streamlit dashboard brings the main findings together in one place. It includes:

- Filters for order status and purchase date.
- Key metrics such as total orders, delivered revenue, average order value, and average delivery time.
- Monthly revenue trends for delivered orders.
- Breakdown of order statuses.
- Customer review-score distribution.
- Top 10 product categories based on sales.
- Automatically generated summaries highlighting key business insights.

What I Worked On

The main goal was to take multiple raw datasets, understand how they relate to each other, and turn them into something useful for business analysis.

The project covers:

1. Exploring all nine datasets and understanding their structure.
2. Checking for missing values, duplicate records, and potential data quality issues.
3. Cleaning and preparing the datasets for analysis.
4. Loading the processed data into a MySQL database.
5. Creating additional features at the order level.
6. Performing exploratory data analysis (EDA) to identify trends and patterns.
7. Building an interactive dashboard to present the results.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Data processing and analysis |
| Pandas, NumPy | Data cleaning and manipulation |
| Matplotlib, Seaborn | Data visualisation and EDA |
| Plotly | Interactive charts |
| MySQL | Storing and querying processed data |
| SQLAlchemy, PyMySQL | Connecting Python with MySQL |
| Streamlit | Building the interactive dashboard |

## Dataset

It contains approximately 100,000 orders made between 2016 and 2018. The dataset is divided into nine CSV files, each representing a different part of the e-commerce platform.

| Dataset | What it contains |
|---|---|
| customers | Customer details and location information |
| geolocation | ZIP-code prefix and geographical coordinates |
| order_items | Products, sellers, prices, and freight charges |
| payments | Payment methods, installments, and payment amounts |
| reviews | Customer ratings and review comments |
| orders | Order status and important order timestamps |
| products | Product details and category information |
| sellers | Seller information and locations |
| category_translation | Product category mapping |

The original CSV files are kept separately from the cleaned datasets so that the raw data remains unchanged.

Project Structure

```text
Cart2Insights/
│
├── data/
│   ├── raw/                 # Original Olist CSV files
│   └── processed/           # Cleaned and engineered datasets
│
├── docs/
│   └── data_dictionary.csv
│
├── notebooks/
│   ├── 02_data_dictionary.ipynb
│   ├── 03_data_quality_analysis.ipynb
│   ├── 04_data_cleaning_preprocessing.ipynb
│   ├── 05_mysql_integration.ipynb
│   ├── 06_feature_engineering.ipynb
│   └── 07_exploratory_data_analysis.ipynb
│
├── streamlit/
│   └── app.py
│
├── data_dictionary_schema.csv
├── erdiagram.png
├── README.md
└── requirements.txt
```

## Data Preparation and Analysis

### Data Quality Checks

Before cleaning the data, I went through the datasets to understand their structure and identify possible issues.

Some of the checks included:

- Dataset dimensions and column data types.
- Missing-value counts across columns.
- Exact duplicate records.
- Repeated values in potential primary-key columns.

### Data Cleaning

The cleaning process mainly involved:

- Removing exact duplicate rows from the processed datasets.
- Converting date columns into appropriate datetime formats.
- Preparing the datasets for further analysis.
- Keeping the original CSV files untouched.

### Feature Engineering

I created additional order-level features to make the analysis easier.

Some of the important columns include:

| Feature | Description |
|---|---|
| `total_order_value` | Sum of product prices and freight charges for an order |
| `delivery_days` | Number of days between purchase and customer delivery |
| `delivery_delay_days` | Difference between actual and estimated delivery dates |
| `customer_order_count` | Total number of orders associated with a customer |

### Exploratory Data Analysis

The EDA notebook focuses on understanding different aspects of the marketplace, including:

- Monthly order revenue trends.
- Distribution of order statuses.
- Customer review scores.
- Sales across different product categories.

## Dashboard Metrics

The dashboard uses the following definitions for its main KPIs:

- **Orders in selection:** Total number of orders matching the selected filters.
- **Delivered revenue:** Sum of product prices and freight charges for delivered orders within the selected date range.
- **Average order value:** Average order value across delivered orders in the selected date range.
- **Average delivery time:** Average number of days between purchase and delivery for delivered orders with valid timestamps.

For order value calculations, I used product prices and freight charges from the order items dataset rather than summing payment records. This avoids potential double counting when an order has multiple payment records.

## Things to Keep in Mind

While working with the dataset, I came across a few points worth mentioning:

- Missing delivery timestamps do not necessarily indicate bad data. Some orders may have been cancelled or may still have been in progress.
- The geolocation dataset contains repeated records. Exact duplicates are removed during processing, but ZIP-code prefixes alone are not treated as unique identifiers.
- The initial data quality checks identified repeated `review_id` values, so I have not assumed that this column is a unique primary key.
- The review-score distribution and average review score are based on available review records and are not affected by the dashboard's order-status and purchase-date filters.
- The analysis highlights patterns and relationships in the data. These should not automatically be interpreted as cause-and-effect relationships.

## Project Scope

The current implementation covers the complete workflow from raw data exploration and preprocessing to MySQL integration, feature engineering, EDA, and dashboard development.

The main focus was to build a working analytics pipeline and make the results accessible through an interactive dashboard. Additional statistical testing and more extensive SQL-based business analysis can be explored as future improvements.

## Author

Gauthum Krishna

Cart2Insights — Decoding E-Commerce Performance
