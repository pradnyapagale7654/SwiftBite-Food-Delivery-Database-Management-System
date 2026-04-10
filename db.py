import mysql.connector
import pandas as pd
import streamlit as st

# ── CONNECTION ─────────────────────────────────────────────────────────
def get_connection():
    return mysql.connector.connect(
        host=st.secrets.get("DB_HOST", "localhost"),
        user=st.secrets.get("DB_USER", "root"),
        password=st.secrets.get("DB_PASSWORD", ""),
        database=st.secrets.get("DB_NAME", "FoodDeliveryDB")
    )

# ── READ ───────────────────────────────────────────────────────────────
def run_query(sql, params=None):
    try:
        conn = get_connection()
        df = pd.read_sql(sql, conn, params=params)
        conn.close()
        return df
    except Exception as e:
        st.error(f"Database error: {e}")
        return pd.DataFrame()

# ── WRITE ──────────────────────────────────────────────────────────────
def run_insert(sql, values):
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(sql, values)
        last_id = cursor.lastrowid
        conn.commit()
        conn.close()
        return last_id
    except Exception as e:
        st.error(f"Insert error: {e}")
        return None

def run_update(sql, values):
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(sql, values)
        rows = cursor.rowcount
        conn.commit()
        conn.close()
        return rows
    except Exception as e:
        st.error(f"Update error: {e}")
        return 0

def run_delete(sql, values):
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(sql, values)
        rows = cursor.rowcount
        conn.commit()
        conn.close()
        return rows
    except Exception as e:
        st.error(f"Delete error: {e}")
        return 0
