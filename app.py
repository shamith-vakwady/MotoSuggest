# app.py
import streamlit as st
import pandas as pd

# --------------------------
# Load dataset
# --------------------------
bikes = pd.read_csv("bikes.csv")  # Make sure bikes.csv is in your project folder

st.title("🏍️ Bike Purchase Helper")

# --------------------------
# Step 1: Select Brand
# --------------------------
st.subheader("Step 1: Choose a Brand")
brands = bikes["Brand"].unique()
brand_choice = st.selectbox("Available Brands", brands)

# --------------------------
# Step 2: Show Bikes of Brand
# --------------------------
st.subheader(f"Step 2: Bikes from {brand_choice}")
brand_bikes = bikes[bikes["Brand"] == brand_choice]

for idx, row in brand_bikes.iterrows():
    st.markdown(f"### {row['Model']}")
    st.write(f"CC: {row['CC']} | Price: ₹{row['Price']} | Power: {row['Power']} HP")

# --------------------------
# Step 3: Compare Bikes
# --------------------------
st.subheader("Step 3: Compare Bikes")
compare_models = st.multiselect("Select bikes to compare", brand_bikes["Model"].tolist())

if compare_models:
    st.write("### Comparison Table")
    compare_data = brand_bikes[brand_bikes["Model"].isin(compare_models)]
    st.table(compare_data[["Model", "CC", "Price", "Power"]])










