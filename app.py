import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

st.title("❤️ Heart Data + Probability Analyzer")

# Load dataset
df = pd.read_csv("heart.csv")

# Preview
st.subheader("Dataset Preview")
st.write(df.head())

# Info
st.subheader("Dataset Info")
st.write("Rows:", df.shape[0])
st.write("Columns:", df.shape[1])
st.write(df.dtypes)

# Missing values
st.subheader("Missing Values")
st.write(df.isnull().sum())

# Column selection
col = st.selectbox("Select Column", df.columns)

if df[col].dtype != "object":
    st.subheader("Statistics")
    st.write("Mean:", df[col].mean())
    st.write("Median:", df[col].median())
    st.write("Mode:", df[col].mode()[0])
    st.write("Variance:", df[col].var())
    st.write("Std Dev:", df[col].std())

    # Histogram
    fig, ax = plt.subplots()
    ax.hist(df[col])
    st.pyplot(fig)

    # Boxplot
    fig, ax = plt.subplots()
    sns.boxplot(x=df[col])
    st.pyplot(fig)

# Heatmap
st.subheader("Correlation Heatmap")
fig, ax = plt.subplots()
numeric_df = df.select_dtypes(include=[np.number])
sns.heatmap(numeric_df.corr(), annot=True)
st.pyplot(fig)

# Probability
st.subheader("Probability Calculator")
value = st.number_input("Enter value")

if st.button("Calculate"):
    prob = len(df[df[col] == value]) / len(df)
    st.write("Probability:", prob)

# Simulation
st.subheader("Simulation")

if st.button("Coin Toss"):
    st.write(pd.Series(np.random.choice(["H", "T"], 100)).value_counts())

if st.button("Dice Roll"):
    st.write(pd.Series(np.random.randint(1,7,100)).value_counts())