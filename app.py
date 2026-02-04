import streamlit as st
from data import load_data
from utils import salary_by_job, salary_vs_experience, jobs_by_location

st.set_page_config(page_title="Job Market Dashboard", layout="wide")

st.title("📊 Job Market Visualization Dashboard")

# Load data
df = load_data()

st.subheader("📄 Job Market Dataset")
st.dataframe(df)

# Charts
st.subheader("💰 Salary by Job Title")
st.pyplot(salary_by_job(df))

st.subheader("📈 Salary vs Experience")
st.pyplot(salary_vs_experience(df))

st.subheader("📍 Jobs by Location")
st.pyplot(jobs_by_location(df))
