import streamlit as st
from db import run_query

st.set_page_config(
    page_title="SwiftBite — Food Delivery",
    page_icon="🍕",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ── CUSTOM CSS ─────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@700;800&family=DM+Sans:wght@300;400;500&display=swap');

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: #0f0f0f;
    border-right: 1px solid #222;
}
[data-testid="stSidebar"] * { color: #ccc !important; }
[data-testid="stSidebar"] .stRadio label { font-size: 0.9rem; }

/* Main background */
.stApp { background: #0d0d0d; color: #f0ebe4; }

/* Metric cards */
[data-testid="metric-container"] {
    background: #161616;
    border: 1px solid #2a2a2a;
    border-radius: 12px;
    padding: 20px !important;
}
[data-testid="metric-container"] label { color: #888 !important; font-size: 0.78rem !important; letter-spacing: 0.1em; text-transform: uppercase; }
[data-testid="metric-container"] [data-testid="stMetricValue"] { color: #f0ebe4 !important; font-family: 'Syne', sans-serif; font-size: 2rem !important; }
[data-testid="metric-container"] [data-testid="stMetricDelta"] { font-size: 0.8rem !important; }

/* Dataframe */
[data-testid="stDataFrame"] { border: 1px solid #222 !important; border-radius: 10px !important; }

/* Buttons */
.stButton > button {
    background: #e8451e !important;
    color: white !important;
    border: none !important;
    border-radius: 100px !important;
    font-family: 'DM Sans', sans-serif !important;
    font-weight: 500 !important;
    letter-spacing: 0.05em !important;
    padding: 10px 24px !important;
    transition: all 0.2s !important;
}
.stButton > button:hover { background: #ff6b3d !important; transform: translateY(-1px); }

/* Inputs */
.stTextInput input, .stNumberInput input, .stSelectbox select, .stTextArea textarea {
    background: #161616 !important;
    border: 1px solid #2a2a2a !important;
    color: #f0ebe4 !important;
    border-radius: 8px !important;
    font-family: 'DM Sans', sans-serif !important;
}
.stTextInput input:focus, .stNumberInput input:focus { border-color: #e8451e !important; box-shadow: 0 0 0 2px rgba(232,69,30,0.15) !important; }

/* Form */
[data-testid="stForm"] {
    background: #161616;
    border: 1px solid #2a2a2a;
    border-radius: 14px;
    padding: 24px;
}

/* Expander */
[data-testid="stExpander"] {
    background: #161616 !important;
    border: 1px solid #2a2a2a !important;
    border-radius: 10px !important;
    margin-bottom: 8px;
}
[data-testid="stExpander"]:hover { border-color: #e8451e !important; }

/* Success / error */
[data-testid="stSuccess"] { background: rgba(72,187,120,0.1) !important; border: 1px solid rgba(72,187,120,0.3) !important; border-radius: 8px !important; }
[data-testid="stError"]   { background: rgba(252,129,129,0.1) !important; border: 1px solid rgba(252,129,129,0.3) !important; border-radius: 8px !important; }

/* Divider */
hr { border-color: #222 !important; }

/* Selectbox */
[data-baseweb="select"] { background: #161616 !important; }
[data-baseweb="select"] * { background: #161616 !important; color: #f0ebe4 !important; }

/* Tabs */
[data-baseweb="tab-list"] { background: #161616 !important; border-radius: 8px; }
[data-baseweb="tab"] { color: #888 !important; }
[aria-selected="true"][data-baseweb="tab"] { color: #e8451e !important; }

/* Slider */
[data-testid="stSlider"] [data-baseweb="slider"] { color: #e8451e; }

/* Page title style */
.page-title {
    font-family: 'Syne', sans-serif;
    font-size: 2.2rem;
    font-weight: 800;
    color: #f0ebe4;
    letter-spacing: -0.02em;
    margin-bottom: 4px;
}
.page-subtitle { color: #666; font-size: 0.9rem; margin-bottom: 24px; }
.accent { color: #e8451e; }
.section-label {
    font-size: 0.7rem;
    letter-spacing: 0.2em;
    text-transform: uppercase;
    color: #e8451e;
    font-weight: 500;
    margin-bottom: 8px;
}
.badge-delivered { background: rgba(72,187,120,0.15); color: #68d391; padding: 3px 10px; border-radius: 100px; font-size: 0.75rem; }
.badge-pending   { background: rgba(240,165,0,0.15);  color: #f0a500; padding: 3px 10px; border-radius: 100px; font-size: 0.75rem; }
.badge-cancelled { background: rgba(252,129,129,0.15);color: #fc8181; padding: 3px 10px; border-radius: 100px; font-size: 0.75rem; }
</style>
""", unsafe_allow_html=True)

# ── SIDEBAR ────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## 🍕 SwiftBite")
    st.markdown("---")
    st.markdown("### Navigation")
    st.markdown("Use the pages below to explore the app.")
    st.markdown("---")
    st.markdown("**Database:** FoodDeliveryDB")
    st.markdown("**Tables:** 9 normalized tables")
    st.markdown("**Queries:** 43 SQL queries")
    st.markdown("---")
    st.caption("DBMS Mini Project · 2025")

# ── HEADER ─────────────────────────────────────────────────────────────
st.markdown('<div class="page-title">SwiftBite <span class="accent">Dashboard</span></div>', unsafe_allow_html=True)
st.markdown('<div class="page-subtitle">Food Delivery Database Management System</div>', unsafe_allow_html=True)
st.divider()

# ── METRICS ────────────────────────────────────────────────────────────
col1, col2, col3, col4, col5 = st.columns(5)

customers   = run_query("SELECT COUNT(*) AS n FROM Customer")
restaurants = run_query("SELECT COUNT(*) AS n FROM Restaurant")
items       = run_query("SELECT COUNT(*) AS n FROM Menu_Item")
orders      = run_query("SELECT COUNT(*) AS n FROM Orders")
revenue     = run_query("SELECT SUM(total_amount) AS n FROM Orders WHERE status != 'Cancelled'")

col1.metric("👤 Customers",    int(customers["n"].iloc[0]) if not customers.empty else 0)
col2.metric("🏪 Restaurants",  int(restaurants["n"].iloc[0]) if not restaurants.empty else 0)
col3.metric("🍔 Menu Items",   int(items["n"].iloc[0]) if not items.empty else 0)
col4.metric("📦 Orders",       int(orders["n"].iloc[0]) if not orders.empty else 0)
col5.metric("💰 Revenue (₹)",  f"{int(revenue['n'].iloc[0]):,}" if not revenue.empty and revenue['n'].iloc[0] else "0")

st.divider()

# ── ORDER STATUS BREAKDOWN ─────────────────────────────────────────────
col_a, col_b = st.columns(2)

with col_a:
    st.markdown('<div class="section-label">Order Status Breakdown</div>', unsafe_allow_html=True)
    status_df = run_query("SELECT status, COUNT(*) AS count FROM Orders GROUP BY status")
    if not status_df.empty:
        for _, row in status_df.iterrows():
            badge_class = {"Delivered": "badge-delivered", "Pending": "badge-pending", "Cancelled": "badge-cancelled"}.get(row["status"], "")
            st.markdown(f'<span class="{badge_class}">{row["status"]}</span>&nbsp;&nbsp;<strong style="color:#f0ebe4">{row["count"]}</strong>', unsafe_allow_html=True)

with col_b:
    st.markdown('<div class="section-label">Payment Methods</div>', unsafe_allow_html=True)
    pay_df = run_query("SELECT method, COUNT(*) AS count, SUM(amount) AS total FROM Payment GROUP BY method")
    if not pay_df.empty:
        st.dataframe(pay_df, use_container_width=True, hide_index=True)

st.divider()

# ── TOP RESTAURANTS & RECENT ORDERS ───────────────────────────────────
col_c, col_d = st.columns(2)

with col_c:
    st.markdown('<div class="section-label">Top Rated Restaurants</div>', unsafe_allow_html=True)
    top_r = run_query("SELECT name, city, rating FROM Restaurant ORDER BY rating DESC LIMIT 5")
    if not top_r.empty:
        st.dataframe(top_r, use_container_width=True, hide_index=True)

with col_d:
    st.markdown('<div class="section-label">Recent Orders</div>', unsafe_allow_html=True)
    recent = run_query("""
        SELECT o.order_id, c.name AS customer, o.status, o.total_amount
        FROM Orders o JOIN Customer c ON o.customer_id=c.customer_id
        ORDER BY o.order_id DESC LIMIT 5
    """)
    if not recent.empty:
        st.dataframe(recent, use_container_width=True, hide_index=True)

st.divider()

# ── CATEGORY BREAKDOWN ─────────────────────────────────────────────────
st.markdown('<div class="section-label">Menu Items by Category</div>', unsafe_allow_html=True)
cat_df = run_query("""
    SELECT c.name AS category, COUNT(m.item_id) AS items,
           MIN(m.price) AS min_price, MAX(m.price) AS max_price, AVG(m.price) AS avg_price
    FROM Category c
    LEFT JOIN Menu_Item m ON c.category_id = m.category_id
    GROUP BY c.category_id, c.name
""")
if not cat_df.empty:
    st.dataframe(cat_df, use_container_width=True, hide_index=True)
