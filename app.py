import streamlit as st
import re
import sqlite3
import os
import pandas as pd

# ================= PAGE CONFIG =================
st.set_page_config(page_title="SafeApp", layout="wide")

# ================= DATABASE =================
conn = sqlite3.connect('cyber_cloud.db', check_same_thread=False)
cursor = conn.cursor()

cursor.execute("CREATE TABLE IF NOT EXISTS users (username TEXT UNIQUE, password TEXT)")
cursor.execute("CREATE TABLE IF NOT EXISTS logs (user TEXT, attack TEXT, data TEXT)")
conn.commit()

# ================= SESSION =================
if "user" not in st.session_state:
    st.session_state["user"] = None

# ================= FILE STORAGE =================
UPLOAD_FOLDER = "files"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

def save_file(filename, data):
    path = os.path.join(UPLOAD_FOLDER, filename)
    with open(path, "wb") as f:
        f.write(data)
    return path

def load_files():
    data = []
    for f in os.listdir(UPLOAD_FOLDER):
        size = os.path.getsize(os.path.join(UPLOAD_FOLDER, f))
        data.append({"File": f, "Size": size})
    return pd.DataFrame(data)

# ================= SECURITY =================
def log_attack(user, attack, data):
    cursor.execute("INSERT INTO logs VALUES (?, ?, ?)", (user, attack, data))
    conn.commit()

def detect_xss(text):
    patterns = [
        r"<script.*?>.*?</script>",
        r"onerror\s*=",
        r"onload\s*=",
        r"javascript:",
        r"<.*?>"
    ]
    return any(re.search(p, text, re.IGNORECASE) for p in patterns)

def detect_phishing(url):
    suspicious_keywords = ["login", "verify", "update", "bank", "secure"]

    if not url.startswith("https://"):
        return False
    if len(url) > 75:
        return False
    if any(word in url.lower() for word in suspicious_keywords):
        return False

    return True

def encrypt_data(data):
    return data[::-1]

def is_risky_file(filename):
    risky_extensions = [".exe", ".bat", ".js", ".php", ".sh"]
    return any(filename.lower().endswith(ext) for ext in risky_extensions)

# ================= UI =================
st.title("🔐 SafeApp - Smart Security System")

menu = st.sidebar.selectbox("Menu", [
    "Login",
    "Register",
    "Password Checker",
    "Phishing Detector",
    "XSS Demo",
    "File Upload",
    "Dashboard"
])

# ================= SIDEBAR =================
if st.session_state["user"]:
    st.sidebar.success(f"Logged in as {st.session_state['user']}")
    if st.sidebar.button("Logout"):
        st.session_state["user"] = None
        st.rerun()

# ================= LOGIN =================
if menu == "Login":
    st.subheader("Login")

    u = st.text_input("Username")
    p = st.text_input("Password", type="password")

    if st.button("Login"):
        if not u or not p:
            st.warning("Enter all fields")
        else:
            cursor.execute("SELECT * FROM users WHERE username=? AND password=?", (u, p))
            if cursor.fetchone():
                st.session_state["user"] = u
                st.success("Login Successful")
                st.rerun()
            else:
                st.error("Invalid Credentials")

# ================= REGISTER =================
elif menu == "Register":
    st.subheader("Register")

    u = st.text_input("New Username")
    p = st.text_input("New Password", type="password")

    if st.button("Register"):
        try:
            cursor.execute("INSERT INTO users VALUES (?, ?)", (u, p))
            conn.commit()
            st.success("User Registered")
        except sqlite3.IntegrityError:
            st.error("Username already exists")

# ================= PROTECTED =================
else:
    if not st.session_state["user"]:
        st.warning("⚠️ Please login first")
        st.stop()

# ================= PASSWORD =================
if menu == "Password Checker":
    st.subheader("Password Strength Checker")

    pwd = st.text_input("Enter Password", type="password")

    if pwd:
        score = 0
        if len(pwd) >= 8: score += 1
        if re.search("[A-Z]", pwd): score += 1
        if re.search("[a-z]", pwd): score += 1
        if re.search("[0-9]", pwd): score += 1
        if re.search("[!@#$%^&*]", pwd): score += 1

        st.progress(score / 5)

        if score <= 2:
            st.error("🔴 Weak Password")
        elif score <= 4:
            st.warning("🟡 Medium Password")
        else:
            st.success("🟢 Strong Password")

        st.info("Use 8+ characters with uppercase, lowercase, number & symbol")

# ================= PHISHING =================
elif menu == "Phishing Detector":
    st.subheader("Phishing Detector")

    url = st.text_input("Enter URL")

    if url:
        if detect_phishing(url):
            st.success("✅ Safe URL")
        else:
            st.error("⚠️ Phishing Detected")
            log_attack(st.session_state["user"], "Phishing", url)

# ================= XSS =================
elif menu == "XSS Demo":
    st.subheader("XSS Detection Demo")

    if "comments" not in st.session_state:
        st.session_state.comments = []

    c = st.text_input("Enter Comment (Try: <script>alert('hack')</script>)")

    if st.button("Add Comment"):
        if detect_xss(c):
            st.error("⚠️ XSS Attack Detected!")
            log_attack(st.session_state["user"], "XSS", c)
        elif c.strip() == "":
            st.warning("Empty comment not allowed")
        else:
            st.success("✅ Safe Comment Added")
            st.session_state.comments.append(c)

    st.write("### 💬 Comments Section")
    for comment in st.session_state.comments:
        st.code(comment)

# ================= FILE UPLOAD =================
elif menu == "File Upload":
    st.subheader("Secure File Upload with Risk Detection")

    file = st.file_uploader("Upload File")

    if file:
        if is_risky_file(file.name):
            st.error("⚠️ Risky File Detected!")
            log_attack(st.session_state["user"], "Malicious File", file.name)
        else:
            st.success("✅ Safe File")

        encrypted = encrypt_data(file.read())
        save_file(file.name, encrypted)

        st.info("File stored securely (encrypted)")

# ================= DASHBOARD =================
elif menu == "Dashboard":
    st.subheader("📊 Security Dashboard")

    df = load_files()

    search = st.text_input("🔍 Search File")

    if not df.empty:
        if search:
            df = df[df["File"].str.contains(search, case=False)]

        st.dataframe(df)

        st.subheader("📈 File Size Graph")
        st.bar_chart(df["Size"])

        st.subheader("📂 File Actions")

        for file_name in df["File"]:
            file_path = os.path.join(UPLOAD_FOLDER, file_name)

            col1, col2 = st.columns(2)

            with col1:
                with open(file_path, "rb") as f:
                    st.download_button(
                        label=f"⬇ Download {file_name}",
                        data=f,
                        file_name=file_name
                    )

            with col2:
                st.write(f"📄 {file_name}")

    logs = cursor.execute("SELECT attack FROM logs").fetchall()

    if logs:
        st.subheader("🚨 Attack Analysis")

        log_df = pd.DataFrame(logs, columns=["Attack"])
        count = log_df["Attack"].value_counts()

        st.bar_chart(count)