import pandas as pd
import streamlit as st
import time
from datetime import datetime, timedelta

# ----------------------------
# 🔐 Login system settings
# ----------------------------
st.set_page_config(page_title="AI Smart Energy Dashboard", layout="wide")

# Stored credentials
if 'USERNAME' not in st.session_state:
    st.session_state.USERNAME = "ramya"
if 'PASSWORD' not in st.session_state:
    st.session_state.PASSWORD = "babitha"

# Login state
if 'authenticated' not in st.session_state:
    st.session_state.authenticated = False
if 'reset_mode' not in st.session_state:
    st.session_state.reset_mode = False

# Logout
if st.sidebar.button("🚪 Logout"):
    st.session_state.authenticated = False
    st.rerun()

# ----------------------------
# 🔐 Login + Reset Flow
# ----------------------------
if not st.session_state.authenticated:
    if st.session_state.reset_mode:
        st.title("🔁 Reset Password")
        answer = st.text_input("Security Question: What’s your favourite color?")
        if answer.lower().strip() == "blue":
            new_pwd = st.text_input("Enter New Password", type="password")
            confirm_pwd = st.text_input("Confirm New Password", type="password")
            if new_pwd and confirm_pwd and new_pwd == confirm_pwd:
                st.session_state.PASSWORD = new_pwd
                st.success("✅ Password reset successfully! Please login again.")
                st.session_state.reset_mode = False
        elif answer:
            st.error("❌ Wrong answer to the security question.")
        if st.button("Back to Login"):
            st.session_state.reset_mode = False
        st.stop()

    st.title("🔐 Login to Smart Energy Dashboard")
    user = st.text_input("Username")
    pwd = st.text_input("Password", type="password")

    col1, col2 = st.columns(2)
    with col1:
        if st.button("Login"):
            if user == st.session_state.USERNAME and pwd == st.session_state.PASSWORD:
                st.success("✅ Login successful!")
                st.session_state.authenticated = True
                st.rerun()
            else:
                st.error("❌ Invalid username or password")
    with col2:
        if st.button("Forgot Password?"):
            st.session_state.reset_mode = True
            st.rerun()
    st.stop()

# ----------------------------
# ✅ AI Energy Dashboard
# ----------------------------

st.title("🤖 AI-Based Smart Energy Monitoring System")

df = pd.read_csv("ai_energy_monitoring.csv")
df['Timestamp'] = pd.to_datetime(df['Timestamp'], errors='coerce')
df = df.sort_values(by='Timestamp').reset_index(drop=True)

essential_devices = ['Refrigerator']

# 🔍 Search + filter controls
search_query = st.text_input("Search by Room No / Type / Device").lower()
block_filter = st.selectbox("Select Block", sorted(df['Block_ID'].unique()))
num_rows = st.slider("Number of entries to simulate", 10, 100, 20)

# Search first, then filter by block and limit
if search_query:
    df = df[
        df['Room_Type'].str.lower().str.contains(search_query) |
        df['Full_Room_Name'].str.lower().str.contains(search_query) |
        df['Device'].str.lower().str.contains(search_query) |
        df['Room_No'].astype(str).str.contains(search_query)
    ]

filtered_df = df[df['Block_ID'] == block_filter].head(num_rows)

if 'device_states' not in st.session_state:
    st.session_state.device_states = {}

# Notification session states
if 'last_notification_time' not in st.session_state:
    st.session_state.last_notification_time = datetime.min
if 'show_notifications' not in st.session_state:
    st.session_state.show_notifications = False
if 'active_messages' not in st.session_state:
    st.session_state.active_messages = []
if 'played_audio' not in st.session_state:
    st.session_state.played_audio = False

# Header
st.subheader(f"🔌 Live AI-Controlled Simulation for Block {block_filter}")

new_alerts = []

# Display room data
for index, row in filtered_df.iterrows():
    key = f"{row['Block_ID']}_{row['Room_No']}_{row['Room_Type']}_{row['Device']}_{index}"

    high_energy = row['Current_Amp'] > 9.0
    person_absent = row['Person_Present'] == 'No'
    is_essential = row['Device'] in essential_devices

    auto_off = False
    message = None

    if person_absent and not is_essential:
        auto_off = True
        message = f"🔔 Room {row['Room_No']} - {row['Room_Type']} (Floor {row['Floor']}) — Person absent. Turning off switch."
    elif high_energy:
        auto_off = True
        message = f"⚡ Room {row['Room_No']} - {row['Room_Type']} (Floor {row['Floor']}) — High current detected! Turning off device."

    if key not in st.session_state.device_states:
        st.session_state.device_states[key] = not auto_off
    else:
        if auto_off:
            st.session_state.device_states[key] = False

    if message:
        new_alerts.append(message)

    # Show all columns
    col1, col2, col3, col4, col5, col6, col7, col8 = st.columns([2, 1.2, 1.5, 2, 2, 1.5, 1.5, 2])
    with col1:
        st.text(row['Timestamp'])
    with col2:
        st.text(f"Room {row['Room_No']}")
    with col3:
        st.text(row['Room_Type'])
    with col4:
        st.text(row['Device'])
    with col5:
        st.text(f"{row['Current_Amp']} A")
    with col6:
        st.text(row['Person_Present'])
    with col7:
        st.text("Yes" if (person_absent or high_energy) else "No")
    with col8:
        st.toggle("Power", value=st.session_state.device_states[key], key=key)

# ⏱️ Notification logic
now = datetime.now()
if now - st.session_state.last_notification_time > timedelta(minutes=5):
    st.session_state.active_messages = new_alerts
    st.session_state.show_notifications = True
    st.session_state.last_notification_time = now
    st.session_state.played_audio = False  # Reset audio flag on new alert batch

# 🔊 Play sound only once per alert batch
if st.session_state.show_notifications and not st.session_state.played_audio:
    st.markdown(
        """
        <audio autoplay>
            <source src="https://www.soundjay.com/buttons/sounds/button-3.mp3" type="audio/mpeg">
        </audio>
        """,
        unsafe_allow_html=True,
    )
    st.session_state.played_audio = True

# 💬 Display active notifications for 1 minute
if st.session_state.show_notifications:
    if (datetime.now() - st.session_state.last_notification_time).seconds < 60:
        for msg in st.session_state.active_messages:
            st.info(msg)
    else:
        st.session_state.show_notifications = False
        st.session_state.active_messages = []
        st.session_state.played_audio = False

# 🔁 Auto-refresh: 1 minute if notifications showing, otherwise 5 mins
if st.session_state.show_notifications:
    time.sleep(60)
    st.rerun()
else:
    time.sleep(300)
    st.rerun()
