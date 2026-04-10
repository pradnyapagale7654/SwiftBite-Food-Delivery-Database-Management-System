import streamlit as st
from db import run_query, run_insert, run_update

st.set_page_config(page_title="Orders — SwiftBite", page_icon="📦", layout="wide")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@700;800&family=DM+Sans:wght@300;400;500&display=swap');
html, body, [class*="css"] { font-family: 'DM Sans', sans-serif; }
.stApp { background: #0d0d0d; color: #f0ebe4; }
[data-testid="stSidebar"] { background: #0f0f0f; border-right: 1px solid #222; }
[data-testid="stSidebar"] * { color: #ccc !important; }
[data-testid="metric-container"] { background: #161616; border: 1px solid #2a2a2a; border-radius: 12px; padding: 20px !important; }
[data-testid="metric-container"] label { color: #888 !important; font-size: 0.78rem !important; letter-spacing: 0.1em; text-transform: uppercase; }
[data-testid="metric-container"] [data-testid="stMetricValue"] { color: #f0ebe4 !important; font-family: 'Syne', sans-serif; font-size: 2rem !important; }
[data-testid="stDataFrame"] { border: 1px solid #222 !important; border-radius: 10px !important; }
.stButton > button { background: #e8451e !important; color: white !important; border: none !important; border-radius: 100px !important; font-weight: 500 !important; padding: 10px 24px !important; }
.stButton > button:hover { background: #ff6b3d !important; }
.stTextInput input, .stNumberInput input, .stTextArea textarea { background: #161616 !important; border: 1px solid #2a2a2a !important; color: #f0ebe4 !important; border-radius: 8px !important; }
[data-testid="stForm"] { background: #161616; border: 1px solid #2a2a2a; border-radius: 14px; padding: 24px; }
[data-baseweb="select"] { background: #161616 !important; }
[data-baseweb="select"] * { background: #161616 !important; color: #f0ebe4 !important; }
[data-testid="stSuccess"] { background: rgba(72,187,120,0.1) !important; border: 1px solid rgba(72,187,120,0.3) !important; border-radius: 8px !important; }
[data-testid="stError"] { background: rgba(252,129,129,0.1) !important; border: 1px solid rgba(252,129,129,0.3) !important; border-radius: 8px !important; }
hr { border-color: #222 !important; }
[data-testid="stExpander"] { background: #161616 !important; border: 1px solid #2a2a2a !important; border-radius: 10px !important; margin-bottom: 8px; }
.page-title { font-family: 'Syne', sans-serif; font-size: 2.2rem; font-weight: 800; color: #f0ebe4; letter-spacing: -0.02em; margin-bottom: 4px; }
.page-subtitle { color: #666; font-size: 0.9rem; margin-bottom: 24px; }
.accent { color: #e8451e; }
.section-label { font-size: 0.7rem; letter-spacing: 0.2em; text-transform: uppercase; color: #e8451e; font-weight: 500; margin-bottom: 8px; }
.badge-delivered { background: rgba(72,187,120,0.15); color: #68d391; padding: 3px 10px; border-radius: 100px; font-size: 0.75rem; font-weight: 500; }
.badge-pending   { background: rgba(240,165,0,0.15); color: #f0a500; padding: 3px 10px; border-radius: 100px; font-size: 0.75rem; font-weight: 500; }
.badge-cancelled { background: rgba(252,129,129,0.15); color: #fc8181; padding: 3px 10px; border-radius: 100px; font-size: 0.75rem; font-weight: 500; }
.badge-confirmed { background: rgba(99,179,237,0.15); color: #63b3ed; padding: 3px 10px; border-radius: 100px; font-size: 0.75rem; font-weight: 500; }
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="page-title">📦 <span class="accent">Orders</span></div>', unsafe_allow_html=True)
st.markdown('<div class="page-subtitle">Place, track, and manage all orders</div>', unsafe_allow_html=True)
st.divider()

# ── SUMMARY METRICS ────────────────────────────────────────────────────
m = run_query("SELECT status, COUNT(*) AS n FROM Orders GROUP BY status")
col1, col2, col3, col4 = st.columns(4)
status_map = {r["status"]: r["n"] for _, r in m.iterrows()} if not m.empty else {}
col1.metric("📦 Total Orders",   run_query("SELECT COUNT(*) AS n FROM Orders")["n"].iloc[0] if not run_query("SELECT COUNT(*) AS n FROM Orders").empty else 0)
col2.metric("✅ Delivered",       status_map.get("Delivered", 0))
col3.metric("🕐 Pending",         status_map.get("Pending", 0))
col4.metric("❌ Cancelled",       status_map.get("Cancelled", 0))
st.divider()

tab1, tab2, tab3 = st.tabs(["📋 All Orders", "➕ Place New Order", "💳 Add Payment"])

# ════════════════════════════════════════
# TAB 1 — VIEW ORDERS (expandable)
# ════════════════════════════════════════
with tab1:
    col_f1, col_f2 = st.columns(2)
    with col_f1:
        status_filter = st.selectbox("Filter by Status", ["All", "Delivered", "Pending", "Cancelled", "Confirmed"])
    with col_f2:
        cust_search = st.text_input("Search by Customer Name", placeholder="e.g. Rahul")

    orders_df = run_query("""
        SELECT o.order_id, c.name AS customer, dp.name AS partner,
               o.status, o.total_amount,
               p.method AS payment, p.status AS pay_status
        FROM Orders o
        JOIN Customer c ON o.customer_id=c.customer_id
        JOIN Delivery_Partner dp ON o.partner_id=dp.partner_id
        LEFT JOIN Payment p ON o.order_id=p.order_id
            AND p.payment_id = (
                SELECT MAX(payment_id) FROM Payment
                WHERE order_id = o.order_id
            )
        GROUP BY o.order_id, c.name, dp.name, o.status, o.total_amount, p.method, p.status
        ORDER BY o.order_id DESC
    """)

    if not orders_df.empty:
        if status_filter != "All":
            orders_df = orders_df[orders_df["status"] == status_filter]
        if cust_search:
            orders_df = orders_df[orders_df["customer"].str.lower().str.contains(cust_search.lower())]

    st.markdown(f'<div class="section-label">{len(orders_df)} orders found</div>', unsafe_allow_html=True)

    if orders_df.empty:
        st.info("No orders match your filters.")
    else:
        for i, (_, row) in enumerate(orders_df.iterrows()):
            icon = {"Delivered":"✅","Pending":"🕐","Cancelled":"❌","Confirmed":"💙"}.get(row["status"],"📦")
            label = f"{icon}  Order #{row['order_id']}  ·  {row['customer']}  ·  ₹{int(row['total_amount'])}"

            with st.expander(label):
                c1, c2, c3, c4 = st.columns(4)
                c1.metric("Total",      f"₹{int(row['total_amount'])}")
                c2.metric("Partner",    row["partner"])
                c3.metric("Payment",    f"{row['payment'] or 'N/A'}")
                c4.metric("Pay Status", row["pay_status"] or "N/A")

                # Items in this order
                items_df = run_query(f"""
                    SELECT m.name AS item, oi.quantity, m.price,
                           (oi.quantity * m.price) AS subtotal
                    FROM Order_Item oi
                    JOIN Menu_Item m ON oi.item_id=m.item_id
                    WHERE oi.order_id = {row['order_id']}
                """)

                if not items_df.empty:
                    st.markdown("**Items Ordered:**")
                    st.dataframe(items_df, use_container_width=True, hide_index=True)
                    st.markdown(f"**Grand Total: ₹{int(items_df['subtotal'].sum())}**")
                else:
                    st.info("No item details found.")

                # Update status
                st.markdown("---")
                new_status = st.selectbox(
                    "Update Status",
                    ["Pending","Confirmed","Delivered","Cancelled"],
                    index=["Pending","Confirmed","Delivered","Cancelled"].index(row["status"])
                    if row["status"] in ["Pending","Confirmed","Delivered","Cancelled"] else 0,
                    key=f"status_{i}_{row['order_id']}"
                )
                if st.button(f"Update Order #{row['order_id']}", key=f"upd_{i}_{row['order_id']}"):
                    run_update("UPDATE Orders SET status=%s WHERE order_id=%s", (new_status, int(row['order_id'])))
                    st.success(f"✅ Order #{row['order_id']} status updated to {new_status}!")
                    st.rerun()

# ════════════════════════════════════════
# TAB 2 — PLACE ORDER
# ════════════════════════════════════════
with tab2:
    st.markdown('<div class="section-label">Place a New Order</div>', unsafe_allow_html=True)

    cust_df    = run_query("SELECT customer_id, name FROM Customer ORDER BY name")
    partner_df = run_query("SELECT partner_id, name FROM Delivery_Partner ORDER BY name")
    item_df    = run_query("""
        SELECT m.item_id, CONCAT(m.name, ' — ₹', m.price, ' (', r.name, ')') AS label,
               m.price
        FROM Menu_Item m JOIN Restaurant r ON m.restaurant_id=r.restaurant_id
        ORDER BY m.name
    """)

    with st.form("place_order_form", clear_on_submit=True):
        col1, col2 = st.columns(2)
        with col1:
            sel_cust    = st.selectbox("Customer *",         cust_df["name"].tolist() if not cust_df.empty else [])
            sel_partner = st.selectbox("Delivery Partner *", partner_df["name"].tolist() if not partner_df.empty else [])
        with col2:
            sel_item = st.selectbox("Menu Item *", item_df["label"].tolist() if not item_df.empty else [])
            qty      = st.number_input("Quantity *", min_value=1, max_value=20, value=1)

        pay_method = st.selectbox("Payment Method", ["UPI", "Card", "Cash", "Wallet"])

        submitted = st.form_submit_button("🛒 Place Order", use_container_width=True)
        if submitted:
            if cust_df.empty or partner_df.empty or item_df.empty:
                st.error("Missing data. Please add customers, partners, and items first.")
            else:
                cust_id  = int(cust_df[cust_df["name"] == sel_cust]["customer_id"].values[0])
                part_id  = int(partner_df[partner_df["name"] == sel_partner]["partner_id"].values[0])
                item_row = item_df[item_df["label"] == sel_item].iloc[0]
                item_id  = int(item_row["item_id"])
                total    = float(item_row["price"]) * qty

                order_id = run_insert(
                    "INSERT INTO Orders (customer_id, partner_id, status, total_amount) VALUES (%s,%s,'Pending',%s)",
                    (cust_id, part_id, total)
                )
                if order_id:
                    run_insert("INSERT INTO Order_Item (order_id, item_id, quantity) VALUES (%s,%s,%s)",
                               (order_id, item_id, qty))
                    run_insert("INSERT INTO Payment (order_id, amount, method, status) VALUES (%s,%s,%s,'Pending')",
                               (order_id, total, pay_method))
                    st.success(f"✅ Order #{order_id} placed! Total: ₹{total:.0f}")
                    st.rerun()

# ════════════════════════════════════════
# TAB 3 — ADD PAYMENT
# ════════════════════════════════════════
with tab3:
    st.markdown('<div class="section-label">Record a Payment</div>', unsafe_allow_html=True)

    unpaid = run_query("""
        SELECT o.order_id, c.name AS customer, o.total_amount, o.status
        FROM Orders o
        JOIN Customer c ON o.customer_id=c.customer_id
        WHERE o.order_id NOT IN (SELECT order_id FROM Payment WHERE status='Completed')
        ORDER BY o.order_id DESC
    """)

    if unpaid.empty:
        st.success("All orders have been paid!")
    else:
        order_opts = {f"#{r['order_id']} — {r['customer']} (₹{int(r['total_amount'])})": r['order_id']
                      for _, r in unpaid.iterrows()}

        with st.form("payment_form", clear_on_submit=True):
            sel_order  = st.selectbox("Select Order *", list(order_opts.keys()))
            pay_method = st.selectbox("Payment Method *", ["UPI", "Card", "Cash", "Wallet"])
            pay_status = st.selectbox("Payment Status *", ["Completed", "Pending", "Refunded"])
            pay_submit = st.form_submit_button("💳 Record Payment", use_container_width=True)

            if pay_submit:
                oid    = int(order_opts[sel_order])
                amount = float(unpaid[unpaid["order_id"] == oid]["total_amount"].values[0])
                pid = run_insert(
                    "INSERT INTO Payment (order_id, amount, method, status) VALUES (%s,%s,%s,%s)",
                    (oid, amount, pay_method, pay_status)
                )
                if pid:
                    st.success(f"✅ Payment recorded for Order #{oid}!")
                    st.rerun()