import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime

st.set_page_config(page_title="Travel & Investment Portal", layout="wide")

# -------------------------------------------------
# Task 1: The Setup & Header
# -------------------------------------------------
st.title("🌍 Travel & Investment Planning Portal")
st.write("Welcome to the **Planning Dashboard**.")
st.write("Use this portal to *plan travel* and manage your **investment strategy**.")

if "app_loaded" not in st.session_state:
    st.success("Application Loaded Successfully!")
    st.session_state.app_loaded = True


# -------------------------------------------------
# Task 2: The Sidebar & Input Controls
# -------------------------------------------------
st.sidebar.header("⚙ User Configuration")

user_name = st.sidebar.text_input("Enter Your Name")

user_level = st.sidebar.radio(
    "Select User Level",
    ["Beginner", "Intermediate", "Advanced"])

continent = st.sidebar.selectbox(
    "Target Continent",
    ["Asia", "Europe", "Africa", "North America"])

interests = st.sidebar.multiselect(
    "Select Interests",
    ["Business Travel","Leisure Travel","Adventure Travel","Cultural Tourism","Luxury Travel"])

budget = st.sidebar.slider(
    "Investment Budget",
    min_value=0,
    max_value=10000,
    value=2000,
    step=500)

if not interests:
    st.sidebar.info("Please select at least one interest.")

if budget == 0:
    st.warning("Investment Budget is 0. Please increase it to continue.")


# -------------------------------------------------
# Task 3: Temporal & Data Handling
# -------------------------------------------------
st.subheader("Project Setup")

col1, col2 = st.columns(2)

with col1:
    start_date = st.date_input("📅 Project Start Date", datetime.today())

with col2:
    daily_budget = budget / 30 if budget > 0 else 0
    st.metric(
        label="💰 Daily Budget Analysis",
        value=f"$ {round(daily_budget, 2)}")

st.subheader("Financial Data Overview")

np.random.seed(10)

data = pd.DataFrame({
    "Date": pd.date_range(start="2026-01-01", periods=5),
    "Category": np.random.choice(["Business Travel","Leisure Travel","Adventure Travel","Cultural Tourism","Luxury Travel"], 5),
    "Amount": np.random.randint(1000, 5000, 5),
    "Status": np.random.choice(["Confirmed", "Pending", "Cancelled"], 5),
    "Growth (%)": np.random.randint(1, 50, 5)
})

st.dataframe(data, use_container_width=True)


# -------------------------------------------------
# Task 4: Logic & Feedback
# -------------------------------------------------
st.subheader("📑 Generate Report")

if st.button("Process Report"):

    if budget > 0:
        st.write("### Summary")

        st.write(
            f"User **{user_name if user_name else 'Guest'}** "
            f"({user_level}) wants to travel to **{continent}** "
            f"starting from **{start_date}**."
        )

        st.write(f"Selected Interests: {', '.join(interests) if interests else 'None'}")
        st.write(f"Total Budget: ${budget}")
        st.write(f"Daily Budget: ${round(daily_budget,2)}")

        st.balloons()
# -------------------------------------------------
# Task 5: Refinement & Error Handling
# -------------------------------------------------
    else:
        st.error("Cannot generate report because budget is zero.")