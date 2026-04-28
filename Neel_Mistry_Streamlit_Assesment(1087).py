import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime

st.title("Streamlit Assessment",text_alignment="center")
st.subheader("Int(1087) - Neel Mistry",text_alignment="center")
st.header("Data Handling and Transformation Tool")

@st.cache_data
def load_file(file):
    return pd.read_csv(file)

if "step" not in st.session_state:
    st.session_state.step = 1
if "df" not in st.session_state:
    st.session_state.df = None
if "mapped_df" not in st.session_state:
    st.session_state.mapped_df = None
if "final_df" not in st.session_state:
    st.session_state.final_df = None

def next_step():
    st.session_state.step += 1
def back_step():
    st.session_state.step -= 1

# Step 1

if st.session_state.step == 1:
    st.subheader("Step 1: Upload File")

    file = st.file_uploader("Upload CSV file", type="csv")

    if file:
        df = load_file(file)
        st.session_state.df = df
        st.success("File uploaded successfully")
        st.dataframe(df.head(100))
        st.button("Next", on_click=next_step)

# Step 2

elif st.session_state.step == 2:
    st.subheader("Step 2: Column Mapping")

    df = st.session_state.df

    user_col = st.selectbox("Select column for User ID", df.columns)
    date_col = st.selectbox("Select column for Transaction Date", df.columns)
    amount_col = st.selectbox("Select column for Amount", df.columns)

    if st.button("Apply Mapping"):
        mapped_df = pd.DataFrame()
        mapped_df["User_ID"] = df[user_col]
        mapped_df["Transaction_Date"] = df[date_col]
        mapped_df["Amount"] = df[amount_col]
        st.session_state.mapped_df = mapped_df
        st.success("Mapping done")
        st.dataframe(mapped_df.head(100))

    col1, col2 = st.columns(2)
    with col1:
        st.button("Back", on_click=back_step)
    with col2:
        if st.session_state.mapped_df is not None:
            st.button("Next", on_click=next_step)

# Step 3

elif st.session_state.step == 3:
    st.subheader("Step 3: Validation and Transformation")

    df = st.session_state.mapped_df.copy()

    st.subheader("Validation")
    df["Amount"] = pd.to_numeric(df["Amount"], errors="coerce")
    df["Transaction_Date"] = pd.to_datetime(df["Transaction_Date"], errors="coerce")
    if df["Amount"].isnull().sum() > 0:
        st.error("Amount column has non-numeric values")
    else:
        st.success("Amount column is valid")
    if df["Transaction_Date"].isnull().sum() > 0:
        st.error("Date column has invalid dates")
    else:
        st.success("Date column is valid")
    st.subheader("Transformations")
    if st.checkbox("Remove duplicate rows"):
        key = st.selectbox("Select column to remove duplicates", df.columns)
        df = df.drop_duplicates(subset=key)
        st.success("Duplicates removed")

    null_choice = st.selectbox("Null Handling",["Do nothing", "Fill with value", "Fill numeric columns with mean"])

    if null_choice == "Fill with value":
        value = st.text_input("Enter value", "Unknown")
        df = df.fillna(value)
        st.success("Null values filled")

    elif null_choice == "Fill numeric columns with mean":
        num_cols = df.select_dtypes(include="number").columns
        df[num_cols] = df[num_cols].fillna(df[num_cols].mean())
        st.success("Numeric null values filled with mean")

    if st.checkbox("Create Adjusted Amount"):
        tax = st.number_input("Enter Tax Multiplier", value=1.18)
        df["Adjusted_Amount"] = df["Amount"] * tax
        st.success("Adjusted Amount created")

    st.session_state.final_df = df

    st.dataframe(df.head(100))

    col1, col2 = st.columns(2)
    with col1:
        st.button("Back", on_click=back_step)
    with col2:
        st.button("Next", on_click=next_step)

# Step 4

elif st.session_state.step == 4:
    st.subheader("Step 4: Export File")

    df = st.session_state.final_df
    st.dataframe(df.head(100))

    time = datetime.now().strftime("%Y%m%d_%H%M%S")
    csv = df.to_csv(index=False).encode("utf-8")
    st.download_button("Download CSV",csv,f"standardized_file_{time}.csv","text/csv")
    st.button("Back", on_click=back_step)



