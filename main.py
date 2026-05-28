import streamlit as st
from sqlalchemy import create_engine
import pandas as pd

# This is your "Bridge" to the database
# Replace 'YOUR_PASSWORD' with your actual Supabase password
SUPABASE_URI = "postgresql://postgres:YOUR_PASSWORD@db.yulcfbaxcggjdvpqvzwd.supabase.co:6543/postgres"

st.set_page_config(page_title="Reks Pro", layout="wide")

st.title("Reks Pro Inventory System")

try:
    engine = create_engine(SUPABASE_URI)
    with engine.connect() as conn:
        st.success("Successfully connected to Reks Pro Database!")
        # We will add your inventory tools here soon
except Exception as e:
    st.error(f"Connection Error: {e}")
