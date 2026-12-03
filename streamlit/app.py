import os
import pandas as pd
import plotly.express as px
import streamlit as st

# Page configuration must be the first Streamlit command.
st.set_page_config(
    page_title="Cart2Insights",
    page_icon="🛒",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Premium dark theme
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');
.stApp { background:#0B1120; color:#E5E7EB; font-family:'Inter',sans-serif; }
[data-testid="stHeader"] { background:rgba(11,17,32,.85); }
[data-testid="stSidebar"] { background:#111827; border-right:1px solid #263247; }
[data-testid="stSidebar"] * { color:#D1D5DB; }
.block-container { max-width:1450px; padding-top:2rem; padding-bottom:3rem; }
[data-testid="stMetric"] { background:#151F32; border:1px solid #263750; border-radius:14px; padding:18px 20px; }
[data-testid="stMetricLabel"] { color:#9CA3AF !important; font-size:.82rem; font-weight:600; }
[data-testid="stMetricValue"] { color:#34D399 !important; font-size:1.65rem; font-weight:750; }
[data-testid="stPlotlyChart"] { background:#111827; border:1px solid #263247; border-radius:14px; padding:8px; }
hr { border-color:#263247; }
.eyebrow { color:#34D399; font-size:.78rem; font-weight:700; letter-spacing:2px; margin-bottom:.25rem; }
.hero-title { color:#F9FAFB; font-size:2.45rem; font-weight:800; letter-spacing:-1.5px; margin:0; }
.hero-subtitle { color:#9CA3AF; font-size:1rem; margin-top:.35rem; margin-bottom:1.5rem; }
.insight-card { background:#151F32; border:1px solid #263750; border-radius:12px; padding:16px 18px; margin-bottom:10px; color:#D1D5DB; }
</style>
""", unsafe_allow_html=True)

BASE_PATH = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(BASE_PATH, "data", "processed")


@st.cache_data
def load_data():
    filenames = {
        "orders": "enriched_orders.csv",
        "reviews": "reviews.csv",
        "items": "order_items.csv",
        "products": "products.csv",
    }
    data = {}
    for key, filename in filenames.items():
        path = os.path.join(DATA_PATH, filename)
        if not os.path.exists(path):
            raise FileNotFoundError(
                f"Missing {path}. Run the data preparation notebooks first."
            )
        data[key] = pd.read_csv(path)

    data["orders"]["order_purchase_timestamp"] = pd.to_datetime(
        data["orders"]["order_purchase_timestamp"], errors="coerce"
    )
    for column in ["delivery_days", "delivery_delay_days", "total_order_value"]:
        data["orders"][column] = pd.to_numeric(
            data["orders"][column], errors="coerce"
        )
    return data["orders"], data["reviews"], data["items"], data["products"]


try:
    orders, reviews, items, products = load_data()
except Exception as exc:
    st.error(f"Unable to load dashboard data: {exc}")
    st.stop()

# Header
st.markdown("""
<div style="margin-bottom:1.2rem;">
  <div class="eyebrow">E-COMMERCE INTELLIGENCE</div>
  <div class="hero-title">Cart<span style="color:#34D399;">2</span>Insights</div>
  <div class="hero-subtitle">Decoding performance. Discovering opportunities. · Brazilian E-commerce</div>
</div>
""", unsafe_allow_html=True)

# Sidebar filters
st.sidebar.markdown("## Dashboard Filters")
st.sidebar.caption("Explore order performance using the filters below.")

all_statuses = sorted(orders["order_status"].dropna().unique().tolist())
selected_statuses = st.sidebar.multiselect(
    "Order status", options=all_statuses, default=all_statuses
)

date_values = orders["order_purchase_timestamp"].dropna()
if not date_values.empty:
    min_date, max_date = date_values.min().date(), date_values.max().date()
    selected_dates = st.sidebar.date_input(
        "Purchase date range",
        value=(min_date, max_date),
        min_value=min_date,
        max_value=max_date,
    )
else:
    selected_dates = ()

filtered = orders[orders["order_status"].isin(selected_statuses)].copy()
if isinstance(selected_dates, (tuple, list)) and len(selected_dates) == 2:
    start_date, end_date = selected_dates
    filtered = filtered[
        filtered["order_purchase_timestamp"].dt.date.between(start_date, end_date)
    ]

st.sidebar.divider()
st.sidebar.caption("Cart2Insights · Analytics Dashboard")

# KPIs: revenue and delivery metrics use delivered orders only.
delivered = filtered[filtered["order_status"] == "delivered"].copy()
total_orders = len(filtered)
revenue = delivered["total_order_value"].sum()
aov = delivered["total_order_value"].mean()
avg_delivery = delivered["delivery_days"].mean()

k1, k2, k3, k4 = st.columns(4)
k1.metric("ORDERS IN SELECTION", f"{total_orders:,}")
k2.metric("DELIVERED REVENUE", f"R$ {revenue:,.2f}")
k3.metric("AVERAGE ORDER VALUE", f"R$ {aov:,.2f}" if pd.notna(aov) else "N/A")
k4.metric("AVG. DELIVERY TIME", f"{avg_delivery:.1f} days" if pd.notna(avg_delivery) else "N/A")
st.caption("Revenue, average order value and delivery time use delivered orders only. Order count reflects selected statuses.")
st.divider()

# Monthly revenue
st.subheader("Revenue Performance")
if not delivered.empty:
    valid_delivered = delivered.dropna(subset=["order_purchase_timestamp"]).copy()
    monthly = (
        valid_delivered.groupby(
            valid_delivered["order_purchase_timestamp"].dt.to_period("M")
        )["total_order_value"].sum().reset_index()
    )
    monthly["month"] = monthly["order_purchase_timestamp"].astype(str)
    fig = px.line(
        monthly, x="month", y="total_order_value", markers=True,
        labels={"month": "Month", "total_order_value": "Revenue (R$)"},
        title="Monthly Revenue · Delivered Orders",
    )
    fig.update_traces(line=dict(color="#34D399", width=3), marker=dict(size=7))
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="Inter", color="#D1D5DB"),
        title_font=dict(size=16, color="#F9FAFB"),
        margin=dict(l=20, r=20, t=55, b=20),
        xaxis=dict(showgrid=False), yaxis=dict(gridcolor="#263247", tickprefix="R$ "),
        hovermode="x unified",
    )
    st.plotly_chart(fig, use_container_width=True)
else:
    st.info("No delivered orders match the selected filters.")

# Status and review charts
left, right = st.columns(2)
with left:
    st.subheader("Order Status Distribution")
    if not filtered.empty:
        status_data = filtered["order_status"].value_counts().rename_axis(
            "status"
        ).reset_index(name="count")
        fig = px.pie(
            status_data, names="status", values="count", hole=0.58,
            color_discrete_sequence=["#34D399", "#60A5FA", "#FBBF24", "#F87171",
                                     "#A78BFA", "#22D3EE", "#FB923C", "#94A3B8"],
        )
        fig.update_layout(
            paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
            font=dict(family="Inter", color="#D1D5DB"),
            margin=dict(l=10, r=10, t=20, b=10),
            legend=dict(orientation="h", y=-0.12),
        )
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("No orders match the selected filters.")

with right:
    st.subheader("Customer Review Scores")
    if not reviews.empty:
        review_data = reviews["review_score"].value_counts().sort_index().rename_axis(
            "score"
        ).reset_index(name="count")
        fig = px.bar(
            review_data, x="score", y="count",
            labels={"score": "Review score", "count": "Number of reviews"},
            color_discrete_sequence=["#34D399"],
        )
        fig.update_layout(
            paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
            font=dict(family="Inter", color="#D1D5DB"),
            margin=dict(l=20, r=20, t=20, b=20),
            xaxis=dict(dtick=1, showgrid=False),
            yaxis=dict(gridcolor="#263247"),
        )
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("No review records are available.")

# Top categories
st.subheader("Top Product Categories by Sales")
category_data = items.merge(
    products[["product_id", "product_category_name"]],
    on="product_id", how="left",
)
top_categories = (
    category_data.groupby("product_category_name", dropna=False)["price"]
    .sum().nlargest(10).reset_index()
)
top_categories["product_category_name"] = top_categories[
    "product_category_name"
].fillna("Unknown")

if not top_categories.empty:
    fig = px.bar(
        top_categories.sort_values("price"),
        x="price", y="product_category_name", orientation="h",
        labels={"price": "Product sales (R$)", "product_category_name": "Category"},
        color_discrete_sequence=["#34D399"],
    )
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="Inter", color="#D1D5DB"),
        margin=dict(l=20, r=20, t=20, b=20),
        xaxis=dict(gridcolor="#263247", tickprefix="R$ "),
        yaxis=dict(showgrid=False),
    )
    st.plotly_chart(fig, use_container_width=True)

# Business insights
st.divider()
st.subheader("Business Insights")

if not delivered.empty:
    delay_values = delivered["delivery_delay_days"].dropna()
    if not delay_values.empty:
        early_on_time_pct = delay_values.le(0).mean() * 100
        st.markdown(
            f'<div class="insight-card"><b style="color:#34D399;">Fulfilment</b><br>'
            f'{early_on_time_pct:.1f}% of delivered orders with available delay data '
            'arrived on or before the estimated date.</div>',
            unsafe_allow_html=True,
        )

if not top_categories.empty:
    best_category = top_categories.loc[top_categories["price"].idxmax(), "product_category_name"]
    st.markdown(
        f'<div class="insight-card"><b style="color:#34D399;">Product performance</b><br>'
        f'<b>{best_category}</b> is the highest-sales category in this analysis.</div>',
        unsafe_allow_html=True,
    )

if not reviews.empty:
    average_review = reviews["review_score"].mean()
    st.markdown(
        f'<div class="insight-card"><b style="color:#34D399;">Customer experience</b><br>'
        f'The average recorded customer review score is <b>{average_review:.2f} / 5</b>.</div>',
        unsafe_allow_html=True,
    )

st.caption("Cart2Insights · E-Commerce Performance Analytics")
