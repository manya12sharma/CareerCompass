import streamlit as st
from auth import add_user, login_user, update_profile, change_password, get_user_by_id

st.set_page_config(page_title="CareerCompass", page_icon="🧭", layout="wide")

# ----------------- Sidebar Menu -----------------
menu = ["Login", "Signup"]
if "user" in st.session_state:
    menu = ["Dashboard", "Profile", "Change Password", "Logout"]

choice = st.sidebar.selectbox("Menu", menu)

# ----------------- Signup -----------------
if choice == "Signup":
    st.title("🧭 CareerCompass - Signup")
    name = st.text_input("Full Name")
    email = st.text_input("Email")
    password = st.text_input("Password", type="password")

    if st.button("Create Account"):
        if name and email and password:
            try:
                add_user(name, email, password)
                st.success("✅ Account created! Go to Login.")
            except:
                st.error("⚠️ Email already exists.")
        else:
            st.warning("Please fill all fields.")

# ----------------- Login -----------------
elif choice == "Login":
    st.title("🔑 Login to CareerCompass")
    email = st.text_input("Email")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        user = login_user(email, password)
        if user:
            st.session_state['user'] = user
            st.success(f"Welcome {user[1]} 🎉")
        else:
            st.error("Invalid email or password")

# ----------------- Dashboard -----------------
elif choice == "Dashboard":
    user = st.session_state['user']
    st.title(f"📊 Welcome, {user[1]}!")
    st.info("This is your personal dashboard. Resume & growth tracking will come next.")

    st.subheader("🔹 Account Info")
    st.write(f"**Email:** {user[2]}")
    st.write(f"**Joined On:** {user[6]}")
    st.write(f"**Last Login:** {user[7]}")

# ----------------- Profile -----------------
elif choice == "Profile":
    user = get_user_by_id(st.session_state['user'][0])
    st.title("👤 My Profile")

    name = st.text_input("Full Name", user[1])
    bio = st.text_area("Bio", user[4] if user[4] else "")
    skills = st.text_input("Skills (comma-separated)", user[5] if user[5] else "")

    if st.button("Update Profile"):
        update_profile(user[0], name, bio, skills)
        st.success("Profile updated successfully!")

# ----------------- Change Password -----------------
elif choice == "Change Password":
    st.title("🔒 Change Password")
    new_password = st.text_input("New Password", type="password")
    if st.button("Update Password"):
        if new_password:
            change_password(st.session_state['user'][0], new_password)
            st.success("Password updated successfully!")
        else:
            st.warning("Enter a new password.")

# ----------------- Logout -----------------
elif choice == "Logout":
    if "user" in st.session_state:
        del st.session_state['user']
        st.success("Logged out successfully")
