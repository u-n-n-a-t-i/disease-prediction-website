import streamlit as st
import pandas as pd
import sqlite3
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

# ---------- Setup ----------
st.set_page_config(page_title="Disease Predictor", layout="centered")

# ---------- Soft UI with Dynamic Background ----------
def load_soft_ui(page="login"):
    
    # Background images
    login_bg = "https://as2.ftcdn.net/v2/jpg/04/24/30/93/1000_F_424309320_UkOxg2z3sq7yXwGnWCO6xBXkRI4byhnI.jpg"
    dashboard_bg = "https://www.teahub.io/photos/full/175-1758883_medical-background-free-image-background-for-hospital-website.png"

    bg = login_bg if page == "login" else dashboard_bg

    st.markdown(f"""
    <style>

    .stApp {{
        background: url("{bg}");
        background-size: cover;
        background-position: center;
        font-family: 'Segoe UI', sans-serif;
    }}

    /* Overlay for readability */
    .stApp::before {{
        content: "";
        position: fixed;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        background: rgba(255, 240, 235, 0.6);
        z-index: -1;
    }}

    /* Glass Container */
    .block-container {{
        background: rgba(255,255,255,0.85);
        padding: 2rem;
        border-radius: 20px;
        backdrop-filter: blur(12px);
        box-shadow: 0px 10px 30px rgba(0,0,0,0.1);
        animation: fadeIn 0.6s ease-in-out;
    }}

    /* Animation */
    @keyframes fadeIn {{
        from {{opacity: 0; transform: translateY(10px);}}
        to {{opacity: 1; transform: translateY(0);}}
    }}

    /* Titles */
    h1, h2, h3 {{
        color: #4a3f55;
    }}

    /* Lavender Buttons */
    div.stButton > button {{
        background: #e6e6fa;
        color: #3d2c4d;
        border-radius: 14px;
        border: none;
        padding: 0.5rem 1.2rem;
        transition: all 0.2s ease-in-out;
    }}

    div.stButton > button:hover {{
        background: #d8bfd8;
        transform: translateY(-2px) scale(1.03);
        box-shadow: 0 6px 15px rgba(0,0,0,0.1);
    }}

    div.stButton > button:active {{
        transform: scale(1.08);
    }}

    /* Black Slider */
    .stSlider > div > div > div > div {{
        background-color: black !important;
    }}

    /* Inputs */
    input, textarea {{
        border-radius: 10px !important;
        border: 1px solid #ccc !important;
    }}

    /* Sidebar */
    section[data-testid="stSidebar"] {{
        background: rgba(255,255,255,0.8);
        backdrop-filter: blur(10px);
    }}

    </style>
    """, unsafe_allow_html=True)


# ---------- Database ----------
conn = sqlite3.connect('users.db', check_same_thread=False)
cursor = conn.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS users (
    username TEXT UNIQUE,
    password TEXT,
    role TEXT
)
''')

cursor.execute('''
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
''')

conn.commit()

# ---------- Model ----------
@st.cache_resource
def train_model():
    df = pd.read_csv("dataset1.csv")

    X = df.drop("Disease", axis=1)
    y = df["Disease"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)

    accuracy = accuracy_score(y_test, model.predict(X_test))
    return model, accuracy

model, model_accuracy = train_model()

# ---------- Login/Register ----------
def login_page():
    load_soft_ui("login")   # 🔐 login background

    st.title("🔐 Login / Register")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")
    role = st.selectbox("Role", ["Patient", "Admin"])

    col1, col2 = st.columns(2)

    with col1:
        if st.button("Login"):
            result = cursor.execute(
                "SELECT * FROM users WHERE username=? AND password=? AND role=?",
                (username, password, role)
            ).fetchone()

            if result:
                st.session_state.logged_in = True
                st.session_state.username = username
                st.session_state.role = role
                st.success("Login successful")
                st.rerun()
            else:
                st.error("Invalid credentials")

    with col2:
        if st.button("Register"):
            try:
                cursor.execute(
                    "INSERT INTO users VALUES (?, ?, ?)",
                    (username, password, role)
                )
                conn.commit()
                st.success("Registered successfully")
            except:
                st.error("Username already exists")

# ---------- Dashboard ----------
def dashboard(username):
    load_soft_ui("dashboard")   # 🧠 prediction background

    st.sidebar.success(f"Patient: {username}")

    if st.sidebar.button("Logout"):
        st.session_state.logged_in = False
        st.rerun()

    st.title("🧠 Disease Prediction")
    st.write(f"Model Accuracy: **{model_accuracy:.2%}**")

    fever = st.slider("Fever (°F)", 96.0, 106.0, 98.6)
    headache = st.slider("Headache", 0.0, 10.0, 5.0)
    cough = st.slider("Cough", 0.0, 10.0, 5.0)
    fatigue = st.slider("Fatigue", 0.0, 10.0, 5.0)
    body_pain = st.slider("Body Pain", 0.0, 10.0, 5.0)

    if st.button("Predict"):
        input_df = pd.DataFrame([{
            "Fever": fever,
            "Headache": headache,
            "Cough": cough,
            "Fatigue": fatigue,
            "Body_Pain": body_pain
        }])

        prediction = model.predict(input_df)[0]
        st.success(f"Predicted Disease: {prediction}")

        cursor.execute('''
        INSERT INTO reports 
        (username, fever, headache, cough, fatigue, body_pain, prediction, timestamp)
        VALUES (?, ?, ?, ?, ?, ?, ?, datetime('now'))
        ''', (username, fever, headache, cough, fatigue, body_pain, prediction))

        conn.commit()

    st.subheader("📁 History")

    data = cursor.execute('''
    SELECT fever, headache, cough, fatigue, body_pain, prediction, timestamp
    FROM reports WHERE username=? ORDER BY timestamp DESC
    ''', (username,)).fetchall()

    if data:
        df = pd.DataFrame(data, columns=[
            "Fever", "Headache", "Cough", "Fatigue", "Body Pain", "Prediction", "Time"
        ])
        st.dataframe(df)
    else:
        st.info("No records found")

# ---------- Admin ----------
def admin_panel(username):
    load_soft_ui("dashboard")

    st.sidebar.success(f"Admin: {username}")

    if st.sidebar.button("Logout"):
        st.session_state.logged_in = False
        st.rerun()

    st.title("🛠 Admin Panel")

    st.subheader("Users")
    users = cursor.execute("SELECT username, role FROM users").fetchall()
    st.dataframe(pd.DataFrame(users, columns=["Username", "Role"]))

    st.subheader("Reports")
    reports = cursor.execute("SELECT * FROM reports").fetchall()
    st.dataframe(pd.DataFrame(reports, columns=[
        "Username", "Fever", "Headache", "Cough",
        "Fatigue", "Body Pain", "Prediction", "Time"
    ]))

# ---------- Main ----------
def main():
    if "logged_in" not in st.session_state:
        st.session_state.logged_in = False

    if st.session_state.logged_in:
        if st.session_state.role == "Admin":
            admin_panel(st.session_state.username)
        else:
            dashboard(st.session_state.username)
    else:
        login_page()

if __name__ == "__main__":
    main()