import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("COVID-19 Data Analysis Dashboard")

df = pd.read_csv("covid_data.csv")

st.subheader("Dataset")
st.dataframe(df)

# Total Cases
st.metric("Total Cases", f"{df['Confirmed'].sum():,}")

# Country Selection
country = st.selectbox("Select Country", df["Country"])

filtered = df[df["Country"] == country]

st.subheader("Selected Country Data")
st.dataframe(filtered)

# Bar Chart
st.subheader("Country-wise Confirmed Cases")

fig, ax = plt.subplots()
ax.bar(df["Country"], df["Confirmed"])
plt.xticks(rotation=45)

st.pyplot(fig)

# Pie Chart
st.subheader("Cases Distribution")

fig2, ax2 = plt.subplots()
ax2.pie(df["Confirmed"], labels=df["Country"], autopct="%1.1f%%")
st.pyplot(fig2)

# Top 5 Countries
st.subheader("Top 5 Countries")
st.dataframe(df.nlargest(5, "Confirmed"))

# Statistics
st.subheader("Statistics")
st.write(df.describe())

# Download Button
st.download_button(
    label="Download Dataset",
    data=df.to_csv(index=False),
    file_name="covid_data.csv",
    mime="text/csv"
)