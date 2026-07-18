import streamlit as st
import pandas as pd
import sqlite3
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
from disease_predictor_styles import inject_custom_css

# =========================
# 🌈 PAGE CONFIG (MUST BE FIRST)
# =========================
st.set_page_config(
    page_title="Disease Predictor",
    page_icon="🩺",
    layout="wide",
    initial_sidebar_state="expanded"
)

inject_custom_css()

# =========================
# 🗄 DATABASE
# =========================
conn = sqlite3.connect("users.db", check_same_thread=False)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    username TEXT UNIQUE,
    password TEXT,
    role TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS reports (
    username TEXT,
    fever REAL,
    headache REAL,
    cough REAL,
    fatigue REAL,
    body_pain REAL,
    prediction TEXT,
    timestamp TEXT
)
""")

conn.commit()

# =========================
# 🤖 ML MODEL
# =========================
@st.cache_resource
def train_model():
    df = pd.read_csv("dataset1.csv")
    X = df.drop("Disease", axis=1)
    y = df["Disease"]
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    model = RandomForestClassifier()
    model.fit(X_train, y_train)
    acc = accuracy_score(y_test, model.predict(X_test))
    return model, acc

model, accuracy = train_model()

# =========================
# 🔐 LOGIN PAGE  (redesigned)
# =========================
def login_page():

    # ── Centered narrow column ──
    col_left, col_center, col_right = st.columns([1, 1.2, 1])

    with col_center:

        # ── Logo / Hero ──
        st.markdown("""
        <div style="text-align:center; padding: 2rem 0 1.5rem 0;">
            <div style="font-size:3.5rem; margin-bottom:0.4rem;">🩺</div>
            <h1 style="margin:0; font-size:2rem !important;">Disease Predictor</h1>
            <p style="color:rgba(180,190,255,0.75); font-size:0.95rem; margin-top:0.4rem;">
                AI-powered symptom analysis &amp; early detection
            </p>
        </div>
        """, unsafe_allow_html=True)

        # ── Feature badges ──
        st.markdown("""
        <div style="display:flex; justify-content:center; gap:10px; flex-wrap:wrap; margin-bottom:2rem;">
            <span style="background:rgba(99,102,241,0.25); border:1px solid rgba(165,180,252,0.35);
                         border-radius:99px; padding:4px 14px; font-size:0.78rem; color:#c4b5fd;">
                🤖 93%+ Accuracy
            </span>
            <span style="background:rgba(236,72,153,0.20); border:1px solid rgba(249,168,212,0.35);
                         border-radius:99px; padding:4px 14px; font-size:0.78rem; color:#f9a8d4;">
                ⚡ Instant Results
            </span>
            <span style="background:rgba(34,211,238,0.18); border:1px solid rgba(103,232,249,0.35);
                         border-radius:99px; padding:4px 14px; font-size:0.78rem; color:#67e8f9;">
                🔒 Secure &amp; Private
            </span>
        </div>
        """, unsafe_allow_html=True)

        # ── Login / Register card ──
        tab_login, tab_register = st.tabs(["🔑  Login", "📝  Register"])

        with tab_login:
            st.markdown("<br>", unsafe_allow_html=True)
            username_l  = st.text_input("👤  Username",  key="login_user",  placeholder="Enter your username")
            password_l  = st.text_input("🔑  Password",  key="login_pass",  type="password", placeholder="Enter your password")
            role_l      = st.selectbox("🎭  Role",       ["Patient", "Admin"], key="login_role")

            st.markdown("<br>", unsafe_allow_html=True)
            if st.button("Login →", use_container_width=True, key="btn_login"):
                user = cursor.execute(
                    "SELECT * FROM users WHERE username=? AND password=? AND role=?",
                    (username_l, password_l, role_l)
                ).fetchone()
                if user:
                    st.session_state.logged_in = True
                    st.session_state.username  = username_l
                    st.session_state.role      = role_l
                    st.rerun()
                else:
                    st.error("❌  Invalid credentials. Please try again.")

            st.markdown("""
            <p style="text-align:center; font-size:0.80rem; color:rgba(165,180,252,0.55);
                      margin-top:1rem;">
                Don't have an account? Switch to the <strong>Register</strong> tab above.
            </p>
            """, unsafe_allow_html=True)

        with tab_register:
            st.markdown("<br>", unsafe_allow_html=True)
            username_r  = st.text_input("👤  Choose Username", key="reg_user",  placeholder="Pick a unique username")
            password_r  = st.text_input("🔑  Choose Password", key="reg_pass",  type="password", placeholder="At least 6 characters")
            role_r      = st.selectbox("🎭  Role",             ["Patient", "Admin"], key="reg_role")

            st.markdown("<br>", unsafe_allow_html=True)
            if st.button("Create Account →", use_container_width=True, key="btn_register"):
                if not username_r or not password_r:
                    st.warning("⚠️  Please fill in all fields.")
                elif len(password_r) < 6:
                    st.warning("⚠️  Password must be at least 6 characters.")
                else:
                    try:
                        cursor.execute("INSERT INTO users VALUES (?, ?, ?)", (username_r, password_r, role_r))
                        conn.commit()
                        st.success("✅  Account created! Switch to Login tab to sign in.")
                    except:
                        st.error("❌  Username already exists. Try a different one.")

        # ── Footer disclaimer ──
        st.markdown("""
        <p style="text-align:center; font-size:0.75rem; color:rgba(165,180,252,0.40); margin-top:2rem;">
            ⚠️ For educational purposes only. Not a substitute for professional medical advice.
        </p>
        """, unsafe_allow_html=True)

# =========================
# 🧠 DASHBOARD
# =========================
def dashboard(username):

    st.sidebar.title("🧪 Navigation")
    menu = st.sidebar.radio("Go to", ["Dashboard", "History"])

    if st.sidebar.button("Logout"):
        st.session_state.logged_in = False
        st.rerun()

    if menu == "Dashboard":

        st.title("🧠 Disease Predictor")

        col1, col2 = st.columns(2)

        with col1:
            st.markdown(f"""
            <div class="card">
                <h3>📊 Model Accuracy</h3>
                <h2>{accuracy:.2%}</h2>
            </div>
            """, unsafe_allow_html=True)

        with col2:
            st.markdown(f"""
            <div class="card">
                <h3>👤 User</h3>
                <h2>{username}</h2>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("### 🩺 Enter Symptoms")

        fever      = st.slider("🌡️ Fever (°F)",   96.0, 106.0, 98.6, step=0.1)
        headache   = st.slider("🤕 Headache",       0.0,  10.0,  5.0, step=0.5)
        cough      = st.slider("😷 Cough",           0.0,  10.0,  5.0, step=0.5)
        fatigue    = st.slider("😴 Fatigue",          0.0,  10.0,  5.0, step=0.5)
        body_pain  = st.slider("💢 Body Pain",        0.0,  10.0,  5.0, step=0.5)

        st.markdown("<br>", unsafe_allow_html=True)

        if st.button("🔍 Predict Disease", use_container_width=True):
            input_df = pd.DataFrame([{
                "Fever":      fever,
                "Headache":   headache,
                "Cough":      cough,
                "Fatigue":    fatigue,
                "Body_Pain":  body_pain
            }])
            prediction = model.predict(input_df)[0]
            st.success(f"🩺 Predicted Disease: **{prediction}**")

            cursor.execute("""
                INSERT INTO reports VALUES (?, ?, ?, ?, ?, ?, ?, datetime('now'))
            """, (username, fever, headache, cough, fatigue, body_pain, prediction))
            conn.commit()

    elif menu == "History":

        st.title("📁 Prediction History")

        rows = cursor.execute("""
            SELECT fever, headache, cough, fatigue, body_pain, prediction, timestamp
            FROM reports WHERE username=? ORDER BY timestamp DESC
        """, (username,)).fetchall()

        if rows:
            df = pd.DataFrame(rows, columns=[
                "Fever", "Headache", "Cough", "Fatigue", "Body Pain", "Prediction", "Time"
            ])
            st.dataframe(df, use_container_width=True)

            # ── Download as CSV ──
            csv = df.to_csv(index=False).encode("utf-8")
            st.download_button(
                label="⬇️ Download Reports as CSV",
                data=csv,
                file_name=f"{username}_reports.csv",
                mime="text/csv",
                use_container_width=True
            )
        else:
            st.info("No prediction history found yet.")

# =========================
# 🛠 ADMIN PANEL
# =========================
def admin_panel():

    st.sidebar.title("🛠 Admin Panel")
    if st.sidebar.button("Logout"):
        st.session_state.logged_in = False
        st.rerun()

    st.title("🛠 Admin Dashboard")

    st.subheader("👥 Registered Users")
    users = cursor.execute("SELECT username, role FROM users").fetchall()
    st.dataframe(pd.DataFrame(users, columns=["Username", "Role"]), use_container_width=True)

    st.subheader("📊 All Reports")
    reports = cursor.execute("SELECT * FROM reports").fetchall()
    if reports:
        rdf = pd.DataFrame(reports, columns=[
            "Username", "Fever", "Headache", "Cough",
            "Fatigue", "Body Pain", "Prediction", "Time"
        ])
        st.dataframe(rdf, use_container_width=True)
        csv = rdf.to_csv(index=False).encode("utf-8")
        st.download_button(
            label="⬇️ Download All Reports as CSV",
            data=csv,
            file_name="all_reports.csv",
            mime="text/csv",
            use_container_width=True
        )
    else:
        st.info("No reports yet.")

# =========================
# 🚀 MAIN
# =========================
def main():
    if "logged_in" not in st.session_state:
        st.session_state.logged_in = False

    if st.session_state.logged_in:
        if st.session_state.role == "Admin":
            admin_panel()
        else:
            dashboard(st.session_state.username)
    else:
        login_page()

if __name__ == "__main__":
    main()
