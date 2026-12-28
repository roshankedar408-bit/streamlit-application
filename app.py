import streamlit as st

st.title("addition of two numbers")

num1 = st.number_input("enter first number")
num2 = st.number_input("enter second number")

if st.button("Add"):
    result = num1+num2
    st.success(f"result:{result}")
