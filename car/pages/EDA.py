import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(page_title="EDA", layout="wide")

st.title("Exploratory Data Analysis")
st.write("This page provides detailed insights into the car dataset using various visualizations.")

# Load Dataset
df = pd.read_csv("Cars_cleaned.csv")

# ------------------------------------
# Dataset Preview
# ------------------------------------
st.header("Dataset Preview")
st.dataframe(df.head())

# ------------------------------------
# Shape
# ------------------------------------
col1, col2 = st.columns(2)

with col1:
    st.metric("Rows", df.shape[0])

with col2:
    st.metric("Columns", df.shape[1])

# ------------------------------------
# Dataset Information
# ------------------------------------
st.header("Dataset Information")

info = pd.DataFrame({
    "Column": df.columns,
    "Data Type": df.dtypes.astype(str),
    "Missing Values": df.isnull().sum().values
})

st.dataframe(info)

# ------------------------------------
# Statistical Summary
# ------------------------------------
st.header("Statistical Summary")

st.dataframe(df.describe())

# ------------------------------------
# Missing Values
# ------------------------------------
st.header("Missing Values")

fig, ax = plt.subplots(figsize=(10,4))
df.isnull().sum().plot(kind="bar", ax=ax)
plt.xticks(rotation=90)
plt.ylabel("Count")
st.pyplot(fig)

# ------------------------------------
# Price Distribution
# ------------------------------------
st.header("Price Distribution")

fig, ax = plt.subplots(figsize=(8,4))
sns.histplot(df["Price"], bins=30, kde=True, ax=ax)
st.pyplot(fig)

# ------------------------------------
# Fuel Type Distribution
# ------------------------------------
st.header("Fuel Type Distribution")

fig, ax = plt.subplots(figsize=(7,4))
sns.countplot(data=df, x="Fuel_Type", ax=ax)
plt.xticks(rotation=20)
st.pyplot(fig)

# ------------------------------------
# Transmission Distribution
# ------------------------------------
st.header("Transmission Distribution")

fig, ax = plt.subplots(figsize=(6,4))
sns.countplot(data=df, x="Transmission", ax=ax)
st.pyplot(fig)

# ------------------------------------
# Company-wise Average Price
# ------------------------------------
st.header("Top 10 Companies by Average Price")

company_price = (
    df.groupby("Company_Name")["Price"]
      .mean()
      .sort_values(ascending=False)
      .head(10)
)

fig, ax = plt.subplots(figsize=(10,5))
company_price.plot(kind="bar", ax=ax)
plt.ylabel("Average Price")
plt.xticks(rotation=45)
st.pyplot(fig)

# ------------------------------------
# Price vs Car Age
# ------------------------------------
st.header("Car Age vs Price")

fig, ax = plt.subplots(figsize=(8,5))
sns.scatterplot(data=df,
                x="Car_Age",
                y="Price",
                hue="Fuel_Type",
                ax=ax)

st.pyplot(fig)

# ------------------------------------
# Price by Fuel Type
# ------------------------------------
st.header("Price by Fuel Type")

fig, ax = plt.subplots(figsize=(8,5))
sns.boxplot(data=df,
            x="Fuel_Type",
            y="Price",
            ax=ax)

plt.xticks(rotation=20)
st.pyplot(fig)

# ------------------------------------
# Seats Distribution
# ------------------------------------
st.header("Seats Distribution")

fig, ax = plt.subplots(figsize=(8,4))
sns.countplot(data=df,
              x="Seats",
              ax=ax)

st.pyplot(fig)

# ------------------------------------
# Correlation Heatmap
# ------------------------------------
st.header("Correlation Heatmap")

numeric = df.select_dtypes(include="number")

fig, ax = plt.subplots(figsize=(12,8))
sns.heatmap(
    numeric.corr(),
    annot=True,
    cmap="coolwarm",
    fmt=".2f",
    ax=ax
)

st.pyplot(fig)