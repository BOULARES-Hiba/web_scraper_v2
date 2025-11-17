import streamlit as st
import pandas as pd
from supabase import create_client
from dotenv import load_dotenv
import os

load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

# create the client
supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

# data loading functions
# the decorator below tells Streamlit to cache (memorize) the result of this function
@st.cache_data(ttl=3600)
def load_all_jobs():
    res = (
        supabase
        .table("jobs")
        .select("*")
        .order("scraped_at", desc=True)
        .execute()
    )
    return pd.DataFrame(res.data)

# retrieve basic statistics about the jobs dataset
@st.cache_data(ttl=3600)
def get_statistics():
    stats = {}

    stats["total_jobs"] = (
        supabase.table("jobs")
        .select("id", count="exact")
        .execute()
        .count
    )

    stats["sources"] = (
        supabase.table("jobs")
        .select("source", count="exact", head=True)
        .execute()
        .count
    )

    stats["companies"] = (
        supabase.table("jobs")
        .select("company", count="exact", head=True)
        .execute()
        .count
    )

    stats["locations"] = (
        supabase.table("jobs")
        .select("location", count="exact", head=True)
        .execute()
        .count
    )

    return stats