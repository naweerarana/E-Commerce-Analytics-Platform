import os
import pandas as pd
import streamlit as st

# ---------------------------
# Config
# ---------------------------
st.set_page_config(page_title="E-Commerce Dashboard", page_icon="🛒", layout="wide")
FILE_PATH = "data/cleaned/final_sales_data.csv"

# ---------------------------
# Load Data
# ---------------------------
@st.cache_data
def load_data():
    if os.path.exists(FILE_PATH):
        df = pd.read_csv(FILE_PATH)
        df["order_purchase_timestamp"] = pd.to_datetime(df["order_purchase_timestamp"], errors="coerce")
        return df
    return pd.DataFrame()

df = load_data()

# ---------------------------
# Landing Page
# ---------------------------

if "started" not in st.session_state:
    st.session_state.started = False

if not st.session_state.started:
    st.markdown("""
    <div style='text-align:center; padding:40px; border-radius:15px; background: linear-gradient(90deg,#2563eb,#06b6d4);'>
        <h1 style='color:white;'>🛒 E-Commerce Analytics Platform</h1>
        <p style='color:white; font-size:20px;'>Intelligent Sales & Business Insights</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    st.markdown("""
    <div style='text-align:center;'>
        <h3>🚀 Platform Capabilities</h3>
        <ul style='list-style-type:none; font-size:16px;'>
            <li>📊 Real-time Analytics Dashboard</li>
            <li>💰 Revenue Tracking</li>
            <li>📦 Top Products & Categories</li>
            <li>🌍 Customer & State Insights</li>
            <li>📈 Monthly Revenue Trends</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

    if st.button("🚀 Enter Dashboard", use_container_width=True):
        st.session_state.started = True
        st.rerun()

    st.stop()




    # Footer on landing page
    st.markdown("<br><br>", unsafe_allow_html=True)
    st.markdown("""
    <div style='text-align:center; color:gray; font-size:12px; padding:10px;'>
    © 2026 E-Commerce Dashboard • Built with Python & Streamlit
    </div>
    """, unsafe_allow_html=True)
    st.stop()

# ---------------------------
# Sidebar Filters
# ---------------------------
st.sidebar.header("📌 Filters")
categories = ["All"] + df["product_category_name"].dropna().unique().tolist()
states = ["All"] + df["customer_state"].dropna().unique().tolist()
selected_category = st.sidebar.selectbox("Select Product Category", categories)
selected_state = st.sidebar.selectbox("Select Customer State", states)

df_filtered = df.copy()
if selected_category != "All":
    df_filtered = df_filtered[df_filtered["product_category_name"] == selected_category]
if selected_state != "All":
    df_filtered = df_filtered[df_filtered["customer_state"] == selected_state]

# ---------------------------
# Analytics Dashboard
# ---------------------------
st.markdown("<h2 style='text-align:center; color:#2563eb;'>📊 Analytics Dashboard</h2>", unsafe_allow_html=True)
st.markdown("---")

if df_filtered.empty:
    st.warning("No data available for selected filters.")
else:
    # Summary KPIs
    revenue = df_filtered["Revenue"].sum()
    orders = df_filtered["order_id"].nunique()
    customers = df_filtered["customer_id"].nunique()
    products = df_filtered["product_id"].nunique()

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("💰 Revenue", f"{revenue:,.0f}")
    col2.metric("🛒 Orders", f"{orders:,}")
    col3.metric("👥 Customers", f"{customers:,}")
    col4.metric("📦 Products", f"{products:,}")

    st.markdown("---")

    # Charts
    st.subheader("📦 Top Categories by Revenue")
    top_cat = df_filtered.groupby("product_category_name")["Revenue"].sum().sort_values(ascending=False).head(10)
    st.bar_chart(top_cat)

    st.subheader("🌍 Top States by Revenue")
    top_state = df_filtered.groupby("customer_state")["Revenue"].sum().sort_values(ascending=False).head(10)
    st.bar_chart(top_state)

    st.subheader("📈 Monthly Revenue Trend")
    trend = df_filtered.groupby(df_filtered["order_purchase_timestamp"].dt.to_period("M"))["Revenue"].sum()
    trend.index = trend.index.astype(str)
    st.line_chart(trend)

# ---------------------------
# Footer at the bottom of dashboard
# ---------------------------
st.markdown("<br><br>", unsafe_allow_html=True)
st.markdown("""
<div style='text-align:center; color:gray; font-size:12px; padding:10px;'>
© 2026 E-Commerce Dashboard • Built with Python & Streamlit
</div>
""", unsafe_allow_html=True)