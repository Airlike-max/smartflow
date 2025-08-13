import streamlit as st
import requests
import os

# Backend API URL
API_URL = os.getenv("API_URL", "http://127.0.0.1:8000")

st.set_page_config(
    page_title="AI Workflow Assistant",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
    .main {
        background-color: #f5f7fa;
        padding: 20px;
        border-radius: 12px;
    }
    .stButton>button {
        background-color: #4CAF50;
        color: white;
        padding: 10px 20px;
        border-radius: 8px;
        border: none;
        font-size: 16px;
        font-weight: bold;
    }
    .stTextInput>div>div>input {
        border-radius: 8px;
        padding: 10px;
        border: 1px solid #ccc;
    }
    </style>
""", unsafe_allow_html=True)

# Sidebar
st.sidebar.image("https://cdn-icons-png.flaticon.com/512/4712/4712100.png", width=80)
st.sidebar.title("📌 მენიუ")
page = st.sidebar.radio("გადასვლა", ["💬 ჩატი", "⚙️ Admin", "ℹ️ ინფორმაცია"])

# --------------------
# Chat Page
# --------------------
if page == "💬 ჩატი":
    st.title("💬 AI ჩატი")
    st.write("დაუკავშირდი AI ასისტენტს და მიიღე პასუხები რეალურ დროში.")

    user_message = st.text_input("შენი შეტყობინება:", "")
    if st.button("📨 გაგზავნა"):
        if user_message.strip():
            try:
                response = requests.post(f"{API_URL}/chat", json={"message": user_message})
                if response.status_code == 200:
                    ai_reply = response.json().get("response", "")
                    st.success(f"🤖 AI: {ai_reply}")
                else:
                    st.error("❌ სერვერთან დაკავშირების შეცდომა.")
            except Exception as e:
                st.error(f"❌ შეცდომა: {e}")
        else:
            st.warning("⚠️ გთხოვთ ჩაწეროთ ტექსტი.")

# --------------------
# Admin Page
# --------------------
elif page == "⚙️ Admin":
    st.title("⚙️ Admin პანელი")
    st.write("აქ შეგიძლიათ მართოთ AI კონფიგურაციები.")

    temperature = st.slider("Temperature", 0.0, 1.0, 0.7, 0.1)
    max_tokens = st.number_input("Max Tokens", min_value=50, max_value=4000, value=512, step=50)

    if st.button("💾 ცვლილებების შენახვა"):
        try:
            response = requests.post(f"{API_URL}/admin/config", json={
                "temperature": temperature,
                "max_tokens": max_tokens
            })
            if response.status_code == 200:
                st.success("✅ კონფიგურაცია წარმატებით შეიცვალა!")
            else:
                st.error("❌ შეცდომა კონფიგურაციის შენახვისას.")
        except Exception as e:
            st.error(f"❌ შეცდომა: {e}")

# --------------------
# Info Page
# --------------------
elif page == "ℹ️ ინფორმაცია":
    st.title("ℹ️ პროექტის შესახებ")
    st.markdown("""
    **AI Workflow Assistant** — პლატფორმა, რომელიც გეხმარებათ:
    - AI-ზე დაფუძნებული რეკომენდაციების მიღებაში
    - სამუშაო პროცესების ავტომატიზაციაში
    - მომხმარებლების მართვაში
    """)

    st.info("📄 მეტი ინფორმაცია იხილეთ README ფაილში.")
