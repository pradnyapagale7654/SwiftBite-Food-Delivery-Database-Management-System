import streamlit as st
from db import run_query, run_insert, run_update, run_delete

st.set_page_config(page_title="Reviews — SwiftBite", page_icon="⭐", layout="wide")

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
.review-card { background: #161616; border: 1px solid #2a2a2a; border-radius: 12px; padding: 18px; margin-bottom: 10px; }
.review-author { font-weight: 500; color: #f0ebe4; }
.review-resto  { color: #e8451e; font-size: 0.85rem; }
.review-comment { color: #aaa; font-style: italic; margin-top: 6px; font-size: 0.9rem; }
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="page-title">⭐ <span class="accent">Reviews</span></div>', unsafe_allow_html=True)
st.markdown('<div class="page-subtitle">Read, write, and manage customer reviews</div>', unsafe_allow_html=True)
st.divider()

tab1, tab2, tab3, tab4 = st.tabs(["📋 All Reviews", "📊 Restaurant Summary", "➕ Write Review", "✏️ Edit / Delete"])

# ════════════════════════════════════════
# TAB 1 — ALL REVIEWS
# ════════════════════════════════════════
with tab1:
    col1, col2 = st.columns(2)
    with col1:
        min_rating = st.slider("Minimum Star Rating", 1, 5, 1)
    with col2:
        resto_filter_df = run_query("SELECT name FROM Restaurant ORDER BY name")
        resto_opts = ["All"] + (resto_filter_df["name"].tolist() if not resto_filter_df.empty else [])
        sel_resto = st.selectbox("Filter by Restaurant", resto_opts)

    df = run_query("""
        SELECT rv.review_id, c.name AS customer, r.name AS restaurant,
               rv.rating, rv.comment
        FROM Review rv
        JOIN Restaurant r ON rv.restaurant_id=r.restaurant_id
        JOIN Customer c   ON rv.customer_id=c.customer_id
        ORDER BY rv.rating DESC
    """)

    if not df.empty:
        df = df[df["rating"] >= min_rating]
        if sel_resto != "All":
            df = df[df["restaurant"] == sel_resto]

    st.markdown(f'<div class="section-label">{len(df)} reviews</div>', unsafe_allow_html=True)

    if df.empty:
        st.info("No reviews match your filters.")
    else:
        # Card view
        for _, row in df.iterrows():
            stars = "⭐" * int(row["rating"])
            st.markdown(f"""
            <div class="review-card">
              <div style="display:flex;justify-content:space-between;align-items:flex-start;">
                <div>
                  <div class="review-author">👤 {row['customer']}</div>
                  <div class="review-resto">🏪 {row['restaurant']}</div>
                  <div class="review-comment">"{row['comment'] or 'No comment'}"</div>
                </div>
                <div style="font-size:1.2rem;">{stars}</div>
              </div>
            </div>
            """, unsafe_allow_html=True)

        st.divider()
        st.dataframe(df, use_container_width=True, hide_index=True)

# ════════════════════════════════════════
# TAB 2 — RESTAURANT SUMMARY
# ════════════════════════════════════════
with tab2:
    st.markdown('<div class="section-label">Average Ratings per Restaurant</div>', unsafe_allow_html=True)
    summary = run_query("""
        SELECT r.name AS restaurant, r.city,
               COUNT(rv.review_id) AS total_reviews,
               ROUND(AVG(rv.rating), 2) AS avg_rating,
               MAX(rv.rating) AS best_rating,
               MIN(rv.rating) AS lowest_rating
        FROM Restaurant r
        LEFT JOIN Review rv ON r.restaurant_id=rv.restaurant_id
        GROUP BY r.restaurant_id, r.name, r.city
        ORDER BY avg_rating DESC
    """)
    if not summary.empty:
        st.dataframe(summary, use_container_width=True, hide_index=True)

    st.divider()
    st.markdown('<div class="section-label">Customers with Most Reviews</div>', unsafe_allow_html=True)
    active = run_query("""
        SELECT c.name AS customer, COUNT(rv.review_id) AS reviews_written,
               ROUND(AVG(rv.rating), 2) AS avg_rating_given
        FROM Customer c
        LEFT JOIN Review rv ON c.customer_id=rv.customer_id
        GROUP BY c.customer_id, c.name
        HAVING reviews_written > 0
        ORDER BY reviews_written DESC
    """)
    if not active.empty:
        st.dataframe(active, use_container_width=True, hide_index=True)

# ════════════════════════════════════════
# TAB 3 — WRITE REVIEW
# ════════════════════════════════════════
with tab3:
    st.markdown('<div class="section-label">Submit a New Review</div>', unsafe_allow_html=True)

    cust_df  = run_query("SELECT customer_id, name FROM Customer ORDER BY name")
    resto_df = run_query("SELECT restaurant_id, name FROM Restaurant ORDER BY name")

    with st.form("add_review_form", clear_on_submit=True):
        col1, col2 = st.columns(2)
        with col1:
            sel_cust  = st.selectbox("Customer *",    cust_df["name"].tolist() if not cust_df.empty else [])
            sel_resto = st.selectbox("Restaurant *",  resto_df["name"].tolist() if not resto_df.empty else [])
        with col2:
            rating  = st.select_slider("Star Rating *", options=[1, 2, 3, 4, 5], value=5)
            comment = st.text_area("Comment", placeholder="Tell us about your experience...")

        submitted = st.form_submit_button("⭐ Submit Review", use_container_width=True)
        if submitted:
            if cust_df.empty or resto_df.empty:
                st.error("No customers or restaurants found.")
            else:
                cust_id  = int(cust_df[cust_df["name"]  == sel_cust]["customer_id"].values[0])
                resto_id = int(resto_df[resto_df["name"] == sel_resto]["restaurant_id"].values[0])
                last = run_insert(
                    "INSERT INTO Review (customer_id, restaurant_id, rating, comment) VALUES (%s,%s,%s,%s)",
                    (cust_id, resto_id, rating, comment.strip())
                )
                if last:
                    st.success(f"✅ Review submitted! {'⭐' * rating}")
                    st.rerun()

# ════════════════════════════════════════
# TAB 4 — EDIT / DELETE
# ════════════════════════════════════════
with tab4:
    st.markdown('<div class="section-label">Edit or Delete a Review</div>', unsafe_allow_html=True)

    edit_df = run_query("""
        SELECT rv.review_id, c.name AS customer, r.name AS restaurant,
               rv.rating, rv.comment
        FROM Review rv
        JOIN Customer c   ON rv.customer_id=c.customer_id
        JOIN Restaurant r ON rv.restaurant_id=r.restaurant_id
        ORDER BY rv.review_id DESC
    """)

    if edit_df.empty:
        st.info("No reviews to edit.")
    else:
        opts = {f"#{r['review_id']} — {r['customer']} → {r['restaurant']} ({r['rating']}⭐)": r['review_id']
                for _, r in edit_df.iterrows()}
        sel_label = st.selectbox("Select Review", list(opts.keys()), key="edit_rev_sel")
        sel_id    = opts[sel_label]
        sel_row   = edit_df[edit_df["review_id"] == sel_id].iloc[0]

        with st.form("edit_review_form"):
            upd_rating  = st.select_slider("Rating", options=[1,2,3,4,5], value=int(sel_row["rating"]))
            upd_comment = st.text_area("Comment", value=sel_row["comment"] or "")

            c1, c2 = st.columns(2)
            with c1:
                save = st.form_submit_button("💾 Save Changes", use_container_width=True)
            with c2:
                delete = st.form_submit_button("🗑️ Delete Review", use_container_width=True)

            if save:
                rows = run_update(
                    "UPDATE Review SET rating=%s, comment=%s WHERE review_id=%s",
                    (upd_rating, upd_comment.strip(), sel_id)
                )
                if rows:
                    st.success("✅ Review updated!")
                    st.rerun()

            if delete:
                rows = run_delete("DELETE FROM Review WHERE review_id=%s", (sel_id,))
                if rows:
                    st.success("🗑️ Review deleted.")
                    st.rerun()
