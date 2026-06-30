import streamlit as st
import pandas as pd

st.title("Streamlit Text input")

name = st.text_input("Enter your name:")

age = st.slider("Select your age:", 0, 100, 25)

st.write(f"Your age is: {age}")

options = ["Select any choice", "Python", "C", "C++", "Java"]

choice = st.selectbox("Choose your favorite programming language:", options)
st.write(f"Your selected choice is : {choice}")

if name:
    st.write(f"Hello, {name}!")

data = {
    "Name": ["Alice", "Bob", "Charlie"],
    "Age": [25, 30, 35],
    "City": ["New York", "Los Angeles", "Chicago"]
}

df = pd.DataFrame(data)
df.to_csv("people_address.csv")
st.write(df)

uploaded_file = st.file_uploader("Choose a csv file", type="csv")

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    st.write(df)