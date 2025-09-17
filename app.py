import streamlit as st
import hashlib
import os
import time
import random
import socket
import pandas as pd
import plotly.express as px
from datetime import datetime

# ----------------------------
# Streamlit Page Config
# ----------------------------
st.set_page_config(
    page_title="Information Ecosphere Analyzer",
    layout="wide",
    page_icon="🌐"
)

st.title("🌐 Information Ecosphere Analyzer")
st.markdown("### *A Real-Time Interactive Platform for FI1965 – Anna University (Regulation 2021)*")
st.caption("Integrating Units I–V: Representation, Tripod, Durability, Infometries, and Intangible Resources")

# ----------------------------
# Sidebar
# ----------------------------
st.sidebar.header("📌 Modules")
modules = [
    "Information Durability Check",
    "Infometry Simulation",
    "Information Tripod",
    "Intangible Resources",
    "Webometric Ping",
    "Session Insights"
]
choice = st.sidebar.radio("Choose a module", modules)

# ----------------------------
# Session Log (for traceability)
# ----------------------------
if "logs" not in st.session_state:
    st.session_state.logs = []

def log_action(action):
    timestamp = datetime.now().strftime("%H:%M:%S")
    st.session_state.logs.append(f"[{timestamp}] {action}")

# ----------------------------
# 1. INFORMATION DURABILITY
# ----------------------------
if choice == "Information Durability Check":
    st.header("📂 Information Durability Check")
    st.write("Upload a file to evaluate **format sustainability, assurance, and risk**.")

    file = st.file_uploader("Upload a file", type=None)
    if file:
        file_details = {
            "filename": file.name,
            "filetype": file.type,
            "filesize (KB)": round(len(file.getvalue()) / 1024, 2),
            "upload_time": str(datetime.now())
        }
        st.json(file_details)

        # Assurance (hash)
        file_hash = hashlib.sha256(file.getvalue()).hexdigest()
        st.code(file_hash, language="bash")

        # Durability analysis
        risky_formats = ["bmp", "doc", "xls", "avi"]
        ext = os.path.splitext(file.name)[1].lower().replace(".", "")
        if ext in risky_formats:
            st.error("⚠️ This format may face long-term **durability issues**.")
        else:
            st.success("✅ This file format is considered **stable and durable**.")

        log_action(f"Analyzed durability of {file.name}")

# ----------------------------
# 2. INFOMETRY SIMULATION
# ----------------------------
elif choice == "Infometry Simulation":
    st.header("📊 Infometry Simulation")
    st.write("Simulating **dynamic & static information transactions** over time...")

    # Generate synthetic logs
    logs = []
    for i in range(15):
        logs.append({
            "TransactionID": i+1,
            "Type": random.choice(["Static", "Dynamic"]),
            "Value": random.randint(100, 1000),
            "Timestamp": str(datetime.now().strftime("%H:%M:%S"))
        })
        time.sleep(0.05)

    df = pd.DataFrame(logs)
    st.dataframe(df)

    # Visualization
    fig = px.line(df, x="TransactionID", y="Value", color="Type", markers=True,
                  title="Transaction Value Trends")
    st.plotly_chart(fig, use_container_width=True)

    avg_val = df["Value"].mean()
    st.metric("Average Transaction Value", f"{avg_val:.2f}")

    log_action("Ran Infometry Simulation")

# ----------------------------
# 3. INFORMATION TRIPOD
# ----------------------------
elif choice == "Information Tripod":
    st.header("🔺 Information Tripod")
    st.write("Classify information, check **Accessibility**, and verify **Assurance**.")

    data_input = st.text_area("Enter some text/information here")
    if data_input:
        # Classification
        if data_input.isnumeric():
            c_type = "Numeric Data"
        elif data_input.isalpha():
            c_type = "Alphabetic Data"
        elif data_input.isalnum():
            c_type = "Alpha-Numeric Data"
        else:
            c_type = "Mixed/Unstructured Data"

        # Accessibility score = proportional to length
        access_score = min(100, len(data_input))

        # Assurance
        hash_val = hashlib.md5(data_input.encode()).hexdigest()

        col1, col2, col3 = st.columns(3)
        col1.metric("Classification", c_type)
        col2.metric("Accessibility Score", f"{access_score}/100")
        col3.code(hash_val, language="bash")

        log_action("Performed Information Tripod analysis")

# ----------------------------
# 4. INTANGIBLE RESOURCES
# ----------------------------
elif choice == "Intangible Resources":
    st.header("🌀 Intangible Resources Simulation")
    st.write("Simulate **FTP, Telnet, Gopher, and IRC-style Chat** with a mini CLI.")

    command = st.text_input("Enter command", placeholder="Try: ftp, telnet, gopher, chat")
    responses = {
        "ftp": "📡 [FTP] Connected to ftp.example.com",
        "telnet": "📟 [Telnet] Connected to remote host",
        "gopher": "📜 [Gopher] Retrieved text-based menu",
        "chat": "💬 [IRC] Joined #infosphere channel",
        "help": "ℹ️ Commands: ftp, telnet, gopher, chat, clear"
    }

    if command:
        if command.lower() == "clear":
            st.session_state.logs = []
            st.success("Session cleared!")
        else:
            st.write(responses.get(command.lower(), "❓ Unknown command. Try `help`."))
            log_action(f"Executed intangible command: {command}")

# ----------------------------
# 5. WEBOMETRIC PING
# ----------------------------
elif choice == "Webometric Ping":
    st.header("🌍 Webometric Ping")
    st.write("Measure **reachability, latency, and availability** of live websites.")

    url = st.text_input("Enter a website (e.g., google.com)", "google.com")
    if st.button("Ping"):
        try:
            ip = socket.gethostbyname(url)
            start = time.time()
            s = socket.create_connection((ip, 80), 2)
            latency = (time.time() - start) * 1000
            s.close()

            col1, col2 = st.columns(2)
            col1.success(f"✅ {url} is reachable at {ip}")
            col2.metric("Latency (ms)", f"{latency:.2f}")

            log_action(f"Pinged {url} successfully")
        except Exception as e:
            st.error(f"❌ Cannot reach {url}: {e}")
            log_action(f"Ping to {url} failed")

# ----------------------------
# 6. SESSION INSIGHTS
# ----------------------------
elif choice == "Session Insights":
    st.header("📖 Session Insights")
    if st.session_state.logs:
        st.write("Here are your actions in this session:")
        for log in st.session_state.logs:
            st.markdown(f"- {log}")
    else:
        st.info("No actions recorded yet.")
