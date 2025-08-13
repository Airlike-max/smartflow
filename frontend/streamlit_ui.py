import streamlit as st
import requests


#Login
st.subheader("login")
username = st.text_input("Username")
password = st.text_input("Password", type="password")

if st.button("Login"):
    res = requests.post("http://localhost:8000/auth/login", json={
        "username": username,
        "password": password
    })

    if res.status_code == 200:
        token = res.json()["access_token"]
        st.success("Logged in successfully!")


        #Display AI config form
        st.subheader("AI Config")
        sistem_prompt = st.text_area("System Prompt")
        if st.button("Save Config"):
            headers = {"Authorization": f"Bearer {token}"}
            config_res = requests.post("http://localhost:8000/admin/ai-config", json={
                "system_prompt": sistem_prompt
            }, headers=headers)
            st.write(config_res.json())
        else:
            st.error("Login failed")


