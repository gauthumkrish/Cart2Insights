# Cart2Insights — Decoding E-Commerce Performance

Cart2Insights is an e-commerce data analytics project built using the Brazilian E-Commerce Public Dataset by Olist. I developed this project to understand how data analytics can be used to study an e-commerce business, from order trends and revenue to delivery performance and customer reviews.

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

## What I Worked On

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
| Jupyter Notebook | Developing and documenting the analysis |

## Dataset

I used the [Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce).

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
| category_translation | Portuguese-to-English product category mapping |

The original CSV files are kept separately from the cleaned datasets so that the raw data remains unchanged.

## Project Structure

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

## Getting Started

Follow these steps to run the project locally.

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/Cart2Insights.git
cd Cart2Insights
```

### 2. Create a virtual environment

For Windows:

```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Install the required libraries

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Add the dataset

Download the Olist dataset from the Kaggle link above.

Extract the nine CSV files and place them inside:

```text
data/raw/
```

Keep the original filenames, as the notebooks use them when loading the datasets.

### 5. Run the notebooks

Open the project in Jupyter Notebook or VS Code and execute the notebooks in sequence.

The workflow starts with understanding the datasets and checking data quality, followed by cleaning, MySQL integration, feature engineering, and exploratory data analysis.

The cleaned datasets are saved in `data/processed/`. The feature-engineering notebook also generates `enriched_orders.csv`.

### 6. Set up MySQL

Make sure MySQL Server is installed and running.

Run the MySQL integration notebook to create the `cart2insights` database and load the processed datasets into their respective tables.

The notebook prompts for the MySQL password when needed. Database credentials should never be uploaded to GitHub.

### 7. Run the Streamlit dashboard

From the project root, execute:

```bash
streamlit run streamlit/app.py
```

Once the application starts, open the local URL displayed in the terminal. By default, Streamlit uses:

```text
http://localhost:8501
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