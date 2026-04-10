import streamlit as st
from db import run_query, run_insert, run_update, run_delete

st.set_page_config(page_title="Customers — SwiftBite", page_icon="👤", layout="wide")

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
.stTextInput input, .stNumberInput input { background: #161616 !important; border: 1px solid #2a2a2a !important; color: #f0ebe4 !important; border-radius: 8px !important; }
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
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="page-title">👤 <span class="accent">Customers</span></div>', unsafe_allow_html=True)
st.markdown('<div class="page-subtitle">View, add, edit, and manage all customers</div>', unsafe_allow_html=True)
st.divider()

tab1, tab2, tab3, tab4 = st.tabs(["📋 All Customers", "🔍 Order History", "➕ Add Customer", "✏️ Edit / Delete"])

# ════════════════════════════════════════
# TAB 1 — VIEW ALL
# ════════════════════════════════════════
with tab1:
    search = st.text_input("🔍 Search by name or email", placeholder="Type to search...")
    df = run_query("SELECT customer_id, name, email, phone FROM Customer ORDER BY customer_id")

    if not df.empty:
        if search:
            df = df[df["name"].str.lower().str.contains(search.lower()) |
                    df["email"].str.lower().str.contains(search.lower())]
        st.markdown(f'<div class="section-label">{len(df)} customers</div>', unsafe_allow_html=True)
        st.dataframe(df, use_container_width=True, hide_index=True)
    else:
        st.info("No customers found.")

# ════════════════════════════════════════
# TAB 2 — ORDER HISTORY
# ════════════════════════════════════════
with tab2:
    st.markdown('<div class="section-label">Customer Order History</div>', unsafe_allow_html=True)

    cust_df = run_query("SELECT customer_id, name FROM Customer ORDER BY name")
    if cust_df.empty:
        st.info("No customers found.")
    else:
        sel_cust = st.selectbox("Select Customer", cust_df["name"].tolist())
        cust_id  = int(cust_df[cust_df["name"] == sel_cust]["customer_id"].values[0])

        col1, col2 = st.columns(2)

        # Order summary
        history_df = run_query(f"""
            SELECT o.order_id, o.status, o.total_amount,
                   p.method AS payment, p.status AS pay_status
            FROM Orders o
            LEFT JOIN Payment p ON o.order_id=p.order_id
            WHERE o.customer_id = {cust_id}
            ORDER BY o.order_id DESC
        """)

        with col1:
            st.markdown(f"**Orders for {sel_cust}:**")
            if history_df.empty:
                st.info("No orders placed yet.")
            else:
                st.dataframe(history_df, use_container_width=True, hide_index=True)
                total_spent = history_df[history_df["status"] != "Cancelled"]["total_amount"].sum()
                st.metric("Total Spent", f"₹{int(total_spent):,}")

        # Itemised history
        with col2:
            st.markdown("**Itemised History:**")
            items_hist = run_query(f"""
                SELECT o.order_id, m.name AS item, oi.quantity,
                       m.price, (oi.quantity * m.price) AS subtotal
                FROM Orders o
                JOIN Order_Item oi ON o.order_id=oi.order_id
                JOIN Menu_Item m   ON oi.item_id=m.item_id
                WHERE o.customer_id = {cust_id}
                ORDER BY o.order_id DESC
            """)
            if items_hist.empty:
                st.info("No item history.")
            else:
                st.dataframe(items_hist, use_container_width=True, hide_index=True)

        # Reviews by this customer
        st.markdown("**Reviews Written:**")
        rev_df = run_query(f"""
            SELECT r.name AS restaurant, rv.rating, rv.comment
            FROM Review rv JOIN Restaurant r ON rv.restaurant_id=r.restaurant_id
            WHERE rv.customer_id = {cust_id}
        """)
        if rev_df.empty:
            st.info("No reviews written.")
        else:
            st.dataframe(rev_df, use_container_width=True, hide_index=True)

# ════════════════════════════════════════
# TAB 3 — ADD CUSTOMER
# ════════════════════════════════════════
with tab3:
    st.markdown('<div class="section-label">Register New Customer</div>', unsafe_allow_html=True)

    with st.form("add_cust_form", clear_on_submit=True):
        col1, col2 = st.columns(2)
        with col1:
            new_name  = st.text_input("Full Name *")
            new_email = st.text_input("Email Address")
        with col2:
            new_phone = st.text_input("Phone Number")

        submitted = st.form_submit_button("➕ Add Customer", use_container_width=True)
        if submitted:
            if not new_name.strip():
                st.error("Name is required.")
            else:
                last = run_insert(
                    "INSERT INTO Customer (name, email, phone) VALUES (%s,%s,%s)",
                    (new_name.strip(), new_email.strip(), new_phone.strip())
                )
                if last:
                    st.success(f"✅ Customer '{new_name}' registered! (ID: {last})")
                    st.rerun()

# ════════════════════════════════════════
# TAB 4 — EDIT / DELETE
# ════════════════════════════════════════
with tab4:
    st.markdown('<div class="section-label">Edit or Delete a Customer</div>', unsafe_allow_html=True)

    edit_df = run_query("SELECT customer_id, name, email, phone FROM Customer ORDER BY name")
    if edit_df.empty:
        st.info("No customers to edit.")
    else:
        opts = {f"#{r['customer_id']} — {r['name']}": r['customer_id'] for _, r in edit_df.iterrows()}
        sel_label = st.selectbox("Select Customer", list(opts.keys()), key="edit_cust_sel")
        sel_id    = opts[sel_label]
        sel_row   = edit_df[edit_df["customer_id"] == sel_id].iloc[0]

        with st.form("edit_cust_form"):
            col1, col2 = st.columns(2)
            with col1:
                upd_name  = st.text_input("Full Name",  value=sel_row["name"])
                upd_email = st.text_input("Email",       value=sel_row["email"] or "")
            with col2:
                upd_phone = st.text_input("Phone",       value=sel_row["phone"] or "")

            c1, c2 = st.columns(2)
            with c1:
                save = st.form_submit_button("💾 Save Changes", use_container_width=True)
            with c2:
                delete = st.form_submit_button("🗑️ Delete Customer", use_container_width=True)

            if save:
                rows = run_update(
                    "UPDATE Customer SET name=%s, email=%s, phone=%s WHERE customer_id=%s",
                    (upd_name.strip(), upd_email.strip(), upd_phone.strip(), sel_id)
                )
                if rows:
                    st.success("✅ Customer updated!")
                    st.rerun()

            if delete:
                rows = run_delete("DELETE FROM Customer WHERE customer_id=%s", (sel_id,))
                if rows:
                    st.success("🗑️ Customer deleted.")
                    st.rerun()
                else:
                    st.error("Cannot delete — customer has existing orders.")
