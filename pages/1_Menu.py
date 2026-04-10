import streamlit as st
from db import run_query, run_insert, run_update, run_delete

st.set_page_config(page_title="Menu — SwiftBite", page_icon="🍔", layout="wide")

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
.page-title { font-family: 'Syne', sans-serif; font-size: 2.2rem; font-weight: 800; color: #f0ebe4; letter-spacing: -0.02em; margin-bottom: 4px; }
.page-subtitle { color: #666; font-size: 0.9rem; margin-bottom: 24px; }
.accent { color: #e8451e; }
.section-label { font-size: 0.7rem; letter-spacing: 0.2em; text-transform: uppercase; color: #e8451e; font-weight: 500; margin-bottom: 8px; }
.item-card { background: #161616; border: 1px solid #2a2a2a; border-radius: 12px; padding: 16px; margin-bottom: 12px; }
.item-name { font-family: 'Syne', sans-serif; font-size: 1.1rem; font-weight: 700; color: #f0ebe4; }
.item-price { font-family: 'Syne', sans-serif; font-size: 1.4rem; color: #e8451e; font-weight: 800; }
.item-meta { color: #666; font-size: 0.8rem; }
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="page-title">🍔 <span class="accent">Menu</span> Items</div>', unsafe_allow_html=True)
st.markdown('<div class="page-subtitle">Browse, filter, add and manage all food items</div>', unsafe_allow_html=True)
st.divider()

# ── TABS ───────────────────────────────────────────────────────────────
tab1, tab2, tab3 = st.tabs(["📋 Browse Menu", "➕ Add Item", "✏️ Edit / Delete"])

# ════════════════════════════════════════
# TAB 1 — BROWSE
# ════════════════════════════════════════
with tab1:
    df_full = run_query("""
        SELECT m.item_id, m.name AS item, m.price,
               r.name AS restaurant, c.name AS category
        FROM Menu_Item m
        JOIN Restaurant r ON m.restaurant_id = r.restaurant_id
        JOIN Category   c ON m.category_id   = c.category_id
        ORDER BY c.name, m.price
    """)

    if df_full.empty:
        st.info("No menu items found.")
    else:
        # Filters
        col1, col2, col3 = st.columns(3)
        with col1:
            cats = ["All"] + sorted(df_full["category"].unique().tolist())
            sel_cat = st.selectbox("Category", cats)
        with col2:
            restos = ["All"] + sorted(df_full["restaurant"].unique().tolist())
            sel_resto = st.selectbox("Restaurant", restos)
        with col3:
            max_p = int(df_full["price"].max())
            price_limit = st.slider("Max Price (₹)", 50, max_p, max_p)

        df = df_full.copy()
        if sel_cat   != "All": df = df[df["category"]   == sel_cat]
        if sel_resto != "All": df = df[df["restaurant"] == sel_resto]
        df = df[df["price"] <= price_limit]

        st.markdown(f'<div class="section-label">{len(df)} items found</div>', unsafe_allow_html=True)

        # Card-style display
        cols = st.columns(2)
        for i, (_, row) in enumerate(df.iterrows()):
            emoji_map = {"Pizza":"🍕","Burger":"🍔","Biryani":"🍛","Beverages":"☕","Dessert":"🍰"}
            em = emoji_map.get(row["category"], "🍽️")
            with cols[i % 2]:
                st.markdown(f"""
                <div class="item-card">
                  <div style="display:flex;justify-content:space-between;align-items:center;">
                    <div>
                      <div class="item-name">{em} {row['item']}</div>
                      <div class="item-meta">📍 {row['restaurant']} &nbsp;·&nbsp; {row['category']}</div>
                    </div>
                    <div class="item-price">₹{int(row['price'])}</div>
                  </div>
                </div>
                """, unsafe_allow_html=True)

        st.divider()
        st.markdown('<div class="section-label">Full Table View</div>', unsafe_allow_html=True)
        st.dataframe(df, use_container_width=True, hide_index=True)

# ════════════════════════════════════════
# TAB 2 — ADD
# ════════════════════════════════════════
with tab2:
    st.markdown('<div class="section-label">Add New Menu Item</div>', unsafe_allow_html=True)

    resto_df = run_query("SELECT restaurant_id, name FROM Restaurant ORDER BY name")
    cat_df   = run_query("SELECT category_id, name FROM Category ORDER BY name")

    with st.form("add_item_form", clear_on_submit=True):
        col1, col2 = st.columns(2)
        with col1:
            new_name  = st.text_input("Item Name *")
            new_price = st.number_input("Price (₹) *", min_value=1, max_value=10000, value=200)
        with col2:
            new_resto = st.selectbox("Restaurant *", resto_df["name"].tolist() if not resto_df.empty else [])
            new_cat   = st.selectbox("Category *",   cat_df["name"].tolist()   if not cat_df.empty else [])

        submitted = st.form_submit_button("➕ Add Item", use_container_width=True)
        if submitted:
            if not new_name.strip():
                st.error("Item name is required.")
            else:
                r_id = int(resto_df[resto_df["name"] == new_resto]["restaurant_id"].values[0])
                c_id = int(cat_df[cat_df["name"]     == new_cat]["category_id"].values[0])
                last = run_insert(
                    "INSERT INTO Menu_Item (name, price, restaurant_id, category_id) VALUES (%s,%s,%s,%s)",
                    (new_name.strip(), new_price, r_id, c_id)
                )
                if last:
                    st.success(f"✅ '{new_name}' added successfully! (ID: {last})")
                    st.rerun()

# ════════════════════════════════════════
# TAB 3 — EDIT / DELETE
# ════════════════════════════════════════
with tab3:
    st.markdown('<div class="section-label">Edit or Delete a Menu Item</div>', unsafe_allow_html=True)

    edit_df = run_query("""
        SELECT m.item_id, m.name AS item, m.price,
               r.name AS restaurant, c.name AS category
        FROM Menu_Item m
        JOIN Restaurant r ON m.restaurant_id=r.restaurant_id
        JOIN Category c   ON m.category_id=c.category_id
        ORDER BY m.item_id
    """)

    if edit_df.empty:
        st.info("No items to edit.")
    else:
        item_options = {f"#{row['item_id']} — {row['item']} (₹{int(row['price'])})": row['item_id']
                        for _, row in edit_df.iterrows()}
        selected_label = st.selectbox("Select Item to Edit", list(item_options.keys()))
        sel_id = item_options[selected_label]
        sel_row = edit_df[edit_df["item_id"] == sel_id].iloc[0]

        resto_df2 = run_query("SELECT restaurant_id, name FROM Restaurant ORDER BY name")
        cat_df2   = run_query("SELECT category_id, name FROM Category ORDER BY name")

        with st.form("edit_item_form"):
            col1, col2 = st.columns(2)
            with col1:
                upd_name  = st.text_input("Item Name",    value=sel_row["item"])
                upd_price = st.number_input("Price (₹)",  value=float(sel_row["price"]), min_value=1.0)
            with col2:
                resto_list = resto_df2["name"].tolist()
                cat_list   = cat_df2["name"].tolist()
                upd_resto  = st.selectbox("Restaurant", resto_list,
                                          index=resto_list.index(sel_row["restaurant"]) if sel_row["restaurant"] in resto_list else 0)
                upd_cat    = st.selectbox("Category", cat_list,
                                          index=cat_list.index(sel_row["category"]) if sel_row["category"] in cat_list else 0)

            c1, c2 = st.columns(2)
            with c1:
                save = st.form_submit_button("💾 Save Changes", use_container_width=True)
            with c2:
                delete = st.form_submit_button("🗑️ Delete Item", use_container_width=True)

            if save:
                r_id = int(resto_df2[resto_df2["name"] == upd_resto]["restaurant_id"].values[0])
                c_id = int(cat_df2[cat_df2["name"]     == upd_cat]["category_id"].values[0])
                rows = run_update(
                    "UPDATE Menu_Item SET name=%s, price=%s, restaurant_id=%s, category_id=%s WHERE item_id=%s",
                    (upd_name.strip(), upd_price, r_id, c_id, sel_id)
                )
                if rows:
                    st.success(f"✅ Item updated successfully!")
                    st.rerun()

            if delete:
                rows = run_delete("DELETE FROM Menu_Item WHERE item_id=%s", (sel_id,))
                if rows:
                    st.success(f"🗑️ Item deleted.")
                    st.rerun()
                else:
                    st.error("Cannot delete — item may be referenced in orders.")
