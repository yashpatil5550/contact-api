import streamlit as st
import requests
import pandas as pd

st.set_page_config(page_title="Contact App", page_icon="📖")

st.title("Contact App using API")

st.write("Click the button below to Fetch the user data from API")

if st.button ("fetch Data"):
    print("Button is Clicked")
    response = requests.get("http://jsonplaceholder.typicode.com/users")
    users = response.json()

st.success("Data fteched successfully")

user_list = []

for user in users:
    user_data = {
        "ID":user["id"],
        "Name":user["name"],
        "Username":user["username"],
        "Email":user["email"],
        "Phone":user["phone"],
        "City":user["address"]["city"],
        "Company":user["company"]
    }
    user_list.append(user_data)

df = pd.DataFrame(user_list)
st.subheader("User Information")
st.dataframe(df, use_container_width=True)