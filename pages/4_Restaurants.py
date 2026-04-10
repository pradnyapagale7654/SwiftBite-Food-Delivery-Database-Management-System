import streamlit as st
from db import run_query, run_insert, run_update, run_delete

st.set_page_config(page_title="Restaurants — SwiftBite", page_icon="🏪", layout="wide")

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
.page-title { font-family: 'Syne', sans-serif; font-size: 2.2rem; font-weight: 800; color: #f0ebe4; letter-spacing: -0.02em; margin-bottom: 4px; }
.page-subtitle { color: #666; font-size: 0.9rem; margin-bottom: 24px; }
.accent { color: #e8451e; }
.section-label { font-size: 0.7rem; letter-spacing: 0.2em; text-transform: uppercase; color: #e8451e; font-weight: 500; margin-bottom: 8px; }
.resto-card { background: #161616; border: 1px solid #2a2a2a; border-radius: 12px; padding: 20px; margin-bottom: 12px; }
.resto-name { font-family: 'Syne', sans-serif; font-size: 1.2rem; font-weight: 700; color: #f0ebe4; }
.resto-meta { color: #666; font-size: 0.85rem; margin-top: 4px; }
.rating { color: #f0a500; font-size: 1.1rem; font-weight: 700; }
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="page-title">🏪 <span class="accent">Restaurants</span></div>', unsafe_allow_html=True)
st.markdown('<div class="page-subtitle">Explore all restaurants, menus, and ratings</div>', unsafe_allow_html=True)
st.divider()

tab1, tab2, tab3, tab4 = st.tabs(["📋 All Restaurants", "🏆 Top Rated", "➕ Add Restaurant", "✏️ Edit / Delete"])

# ════════════════════════════════════════
# TAB 1 — VIEW ALL
# ════════════════════════════════════════
with tab1:
    col1, col2 = st.columns(2)
    df = run_query("SELECT * FROM Restaurant ORDER BY rating DESC")

    with col1:
        cities = ["All"] + (sorted(df["city"].unique().tolist()) if not df.empty else [])
        sel_city = st.selectbox("Filter by City", cities)
    with col2:
        min_rating = st.slider("Minimum Rating", 1.0, 5.0, 1.0, 0.1)

    if not df.empty:
        if sel_city != "All":
            df = df[df["city"] == sel_city]
        df = df[df["rating"] >= min_rating]

    st.markdown(f'<div class="section-label">{len(df)} restaurants found</div>', unsafe_allow_html=True)

    if df.empty:
        st.info("No restaurants match your filters.")
    else:
        cols = st.columns(2)
        for i, (_, row) in enumerate(df.iterrows()):
            with cols[i % 2]:
                stars = "⭐" * int(round(float(row["rating"])))
                st.markdown(f"""
                <div class="resto-card">
                  <div style="display:flex;justify-content:space-between;align-items:center;">
                    <div>
                      <div class="resto-name">🏪 {row['name']}</div>
                      <div class="resto-meta">📍 {row['city']}</div>
                    </div>
                    <div class="rating">{stars} {row['rating']}</div>
                  </div>
                </div>
                """, unsafe_allow_html=True)

        st.divider()
        st.markdown('<div class="section-label">View Menu for Restaurant</div>', unsafe_allow_html=True)
        sel_r = st.selectbox("Select Restaurant", df["name"].tolist(), key="menu_view")
        r_id  = int(df[df["name"] == sel_r]["restaurant_id"].values[0])
        menu  = run_query(f"""
            SELECT m.name AS item, m.price, c.name AS category
            FROM Menu_Item m JOIN Category c ON m.category_id=c.category_id
            WHERE m.restaurant_id = {r_id}
            ORDER BY c.name, m.price
        """)
        if menu.empty:
            st.info("No menu items for this restaurant.")
        else:
            st.dataframe(menu, use_container_width=True, hide_index=True)

# ════════════════════════════════════════
# TAB 2 — TOP RATED
# ════════════════════════════════════════
with tab2:
    st.markdown('<div class="section-label">Restaurant Review Summary</div>', unsafe_allow_html=True)
    top_df = run_query("""
        SELECT r.name AS restaurant, r.city, r.rating AS app_rating,
               COUNT(rv.review_id) AS total_reviews,
               ROUND(AVG(rv.rating), 2) AS avg_user_rating
        FROM Restaurant r
        LEFT JOIN Review rv ON r.restaurant_id=rv.restaurant_id
        GROUP BY r.restaurant_id, r.name, r.city, r.rating
        ORDER BY avg_user_rating DESC, total_reviews DESC
    """)
    if not top_df.empty:
        st.dataframe(top_df, use_container_width=True, hide_index=True)

    st.divider()
    st.markdown('<div class="section-label">Cities with Most Restaurants</div>', unsafe_allow_html=True)
    city_df = run_query("SELECT city, COUNT(*) AS restaurants FROM Restaurant GROUP BY city ORDER BY restaurants DESC")
    if not city_df.empty:
        st.dataframe(city_df, use_container_width=True, hide_index=True)

# ════════════════════════════════════════
# TAB 3 — ADD
# ════════════════════════════════════════
with tab3:
    st.markdown('<div class="section-label">Add New Restaurant</div>', unsafe_allow_html=True)

    with st.form("add_resto_form", clear_on_submit=True):
        col1, col2 = st.columns(2)
        with col1:
            new_name   = st.text_input("Restaurant Name *")
            new_city   = st.text_input("City *")
        with col2:
            new_rating = st.number_input("Rating (0.0 – 5.0)", min_value=0.0, max_value=5.0, value=4.0, step=0.1)

        submitted = st.form_submit_button("➕ Add Restaurant", use_container_width=True)
        if submitted:
            if not new_name.strip() or not new_city.strip():
                st.error("Name and city are required.")
            else:
                last = run_insert(
                    "INSERT INTO Restaurant (name, rating, city) VALUES (%s,%s,%s)",
                    (new_name.strip(), new_rating, new_city.strip())
                )
                if last:
                    st.success(f"✅ '{new_name}' added! (ID: {last})")
                    st.rerun()

# ════════════════════════════════════════
# TAB 4 — EDIT / DELETE
# ════════════════════════════════════════
with tab4:
    st.markdown('<div class="section-label">Edit or Delete a Restaurant</div>', unsafe_allow_html=True)

    edit_df = run_query("SELECT restaurant_id, name, city, rating FROM Restaurant ORDER BY name")
    if edit_df.empty:
        st.info("No restaurants to edit.")
    else:
        opts = {f"#{r['restaurant_id']} — {r['name']} ({r['city']})": r['restaurant_id']
                for _, r in edit_df.iterrows()}
        sel_label = st.selectbox("Select Restaurant", list(opts.keys()), key="edit_resto_sel")
        sel_id    = opts[sel_label]
        sel_row   = edit_df[edit_df["restaurant_id"] == sel_id].iloc[0]

        with st.form("edit_resto_form"):
            col1, col2 = st.columns(2)
            with col1:
                upd_name   = st.text_input("Name",   value=sel_row["name"])
                upd_city   = st.text_input("City",   value=sel_row["city"] or "")
            with col2:
                upd_rating = st.number_input("Rating", value=float(sel_row["rating"]),
                                             min_value=0.0, max_value=5.0, step=0.1)

            c1, c2 = st.columns(2)
            with c1:
                save = st.form_submit_button("💾 Save Changes", use_container_width=True)
            with c2:
                delete = st.form_submit_button("🗑️ Delete Restaurant", use_container_width=True)

            if save:
                rows = run_update(
                    "UPDATE Restaurant SET name=%s, city=%s, rating=%s WHERE restaurant_id=%s",
                    (upd_name.strip(), upd_city.strip(), upd_rating, sel_id)
                )
                if rows:
                    st.success("✅ Restaurant updated!")
                    st.rerun()

            if delete:
                rows = run_delete("DELETE FROM Restaurant WHERE restaurant_id=%s", (sel_id,))
                if rows:
                    st.success("🗑️ Restaurant deleted.")
                    st.rerun()
                else:
                    st.error("Cannot delete — restaurant has menu items or reviews linked to it.")
