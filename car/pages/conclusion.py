import streamlit as st
import pandas as pd

st.set_page_config(page_title="Conclusion", layout="wide")

# Load Dataset
df = pd.read_csv("Cars_cleaned.csv")

st.title(" Conclusion & Key Insights")

st.markdown("---")

# Dataset Summary
st.header(" Dataset Summary")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Cars", len(df))

with col2:
    st.metric("Car Companies", df["Company_Name"].nunique())

with col3:
    st.metric("Fuel Types", df["Fuel_Type"].nunique())

st.markdown("---")

# Key Insights
st.header(" Key Insights")

avg_price = df["Price"].mean()
max_price = df["Price"].max()
min_price = df["Price"].min()

most_common_fuel = df["Fuel_Type"].mode()[0]
most_common_trans = df["Transmission"].mode()[0]
avg_age = df["Car_Age"].mean()

st.success(f"✔ Average Car Price : ₹ {avg_price:,.0f}")
st.success(f"✔ Highest Car Price : ₹ {max_price:,.0f}")
st.success(f"✔ Lowest Car Price : ₹ {min_price:,.0f}")
st.success(f"✔ Most Common Fuel Type : {most_common_fuel}")
st.success(f"✔ Most Common Transmission : {most_common_trans}")
st.success(f"✔ Average Car Age : {avg_age:.1f} Years")

st.markdown("---")

st.header(" Major Findings")

st.markdown("""
- Older cars generally have lower resale prices.
- Fuel type influences the resale value of cars.
- Automatic and manual transmission cars have different price distributions.
- Premium brands have a significantly higher average selling price.
- Price is affected by multiple factors such as company, age, fuel type, transmission, and seating capacity.
- The dataset is suitable for exploratory analysis as well as predictive modeling.
""")

st.markdown("---")

st.header(" Recommendations")

st.info("""
- Perform regular data cleaning before analysis.
- Include additional features such as mileage, engine capacity, and owner history for better prediction.
- Machine Learning models like Linear Regression, Random Forest, or XGBoost can be used to predict car prices.
- Interactive dashboards built with Streamlit help users explore the dataset efficiently.
""")

st.markdown("---")

st.header("Final Conclusion")

st.write("""
This exploratory data analysis provided valuable insights into the used car market.
Several factors—including vehicle age, fuel type, transmission type, and manufacturer—
play an important role in determining resale prices. The visualizations helped identify
patterns, trends, and relationships within the dataset.

Overall, the dataset is clean, informative, and suitable for further predictive analytics,
making it an excellent choice for building machine learning models and business dashboards.
""")

st.markdown("---")

st.caption("Developed using ❤️ Python, Pandas, Matplotlib, Seaborn & Streamlit")