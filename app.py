import streamlit as st

# Page control
if "page" not in st.session_state:
    st.session_state.page = "login"

# ---------------- LOGIN PAGE ----------------
def login_page():
    st.title("Login Page")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        if username == "admin" and password == "1234":
            st.success("Login Successful")
            st.session_state.page = "student"
            st.rerun()

        else:
            st.error("Wrong Username or Password")

# ---------------- STUDENT DETAILS PAGE ----------------
def student_page():
    st.title("Student Details")

    name = st.text_input("Student Name")
    age = st.number_input("Age", min_value=1, max_value=100)
    course = st.text_input("Course")

    if st.button("Submit"):
        st.success("Details Submitted Successfully 🎉")
        st.write("Name:", name)
        st.write("Age:", age)
        st.write("Course:", course)

    if st.button("Logout"):
        st.session_state.page = "login"
        st.rerun() 

# ---------------- PAGE SWITCH ----------------
if st.session_state.page == "login":
    login_page()
else:
    student_page()
