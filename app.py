import streamlit as str
str.title("Hello world")
str.write("")
name = str.text_input("Enter your name:")
age = str.number_input("Enter your age:", min_value=1)
students = [
  {"name": "deepa","age":18},
  {"name": "madhu","age":19}
]
str.table(students)