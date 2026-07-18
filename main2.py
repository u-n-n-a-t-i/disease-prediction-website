import streamlit as st
import pandas as pd
import sqlite3
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

# ---------- Setup ----------
st.set_page_config(page_title="Disease Predictor", layout="centered")

# ---------- Database ----------
conn = sqlite3.connect('users.db', check_same_thread=False)
cursor = conn.cursor()
cursor.execute('''CREATE TABLE IF NOT EXISTS users (username TEXT UNIQUE, password TEXT, role TEXT)''')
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

# ---------- Load Model ----------
@st.cache_resource
def train_model():
    df = pd.read_csv("dataset1.csv")  # Make sure this file exists in the directory
    X = df.drop("Disease", axis=1)
    y = df["Disease"]
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)

    acc = accuracy_score(y_test, model.predict(X_test))
    return model, acc

model, model_accuracy = train_model()

# ---------- Login/Register ----------
def login_page():
    st.title("🔐 Login or Register")
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")
    role = st.selectbox("Login as", ["Patient", "Admin"])

    if st.button("Login"):
        if not username or not password:
            st.warning("Please enter both username and password.")
        else:
            result = cursor.execute(
                "SELECT * FROM users WHERE username=? AND password=? AND role=?",
                (username, password, role)
            ).fetchone()
            if result:
                st.success(f"Logged in as {role}.")
                return username, role
            else:
                st.error("Invalid credentials or role.")

    if st.button("Register"):
        if not username or not password:
            st.warning("Please enter both username and password.")
        else:
            try:
                cursor.execute("INSERT INTO users VALUES (?, ?, ?)", (username, password, role))
                conn.commit()
                st.success(f"Account created as {role}. Please log in.")
            except sqlite3.IntegrityError:
                st.error("Username already exists. Try a different one.")
    return None, None

# ---------- Patient Dashboard ----------
def dashboard(username):
    st.sidebar.success(f"Patient: {username}")
    if st.sidebar.button("🔓 Logout"):
        st.session_state.logged_in = False
        st.session_state.username = None
        st.session_state.role = None
        st.experimental_rerun()

    st.title("🧠 Disease Prediction")
    st.markdown(f"✅ *Model Accuracy: {model_accuracy:.2%}*")

    fever = st.slider("Fever (°F)", 96.0, 106.0, 98.6)
    headache = st.slider("Headache (0–10)", 0.0, 10.0, 5.0)
    cough = st.slider("Cough (0–10)", 0.0, 10.0, 5.0)
    fatigue = st.slider("Fatigue (0–10)", 0.0, 10.0, 5.0)
    body_pain = st.slider("Body Pain (0–10)", 0.0, 10.0, 5.0)

    if st.button("Predict Disease"):
        input_df = pd.DataFrame([{
            "Fever": fever,
            "Headache": headache,
            "Cough": cough,
            "Fatigue": fatigue,
            "Body_Pain": body_pain
        }])
        prediction = model.predict(input_df)[0]

        st.success(f"🩺 Predicted Disease: **{prediction}**")

        cursor.execute('''
            INSERT INTO reports (username, fever, headache, cough, fatigue, body_pain, prediction, timestamp)
            VALUES (?, ?, ?, ?, ?, ?, ?, datetime('now'))
        ''', (username, fever, headache, cough, fatigue, body_pain, prediction))
        conn.commit()

    # Show report history
    st.subheader("📁 Your Past Predictions")
    rows = cursor.execute('''
        SELECT fever, headache, cough, fatigue, body_pain, prediction, timestamp
        FROM reports WHERE username=? ORDER BY timestamp DESC
    ''', (username,)).fetchall()

    if rows:
        history_df = pd.DataFrame(rows, columns=["Fever", "Headache", "Cough", "Fatigue", "Body Pain", "Prediction", "Time"])
        st.dataframe(history_df, use_container_width=True)
    else:
        st.info("No predictions found.")

# ---------- Admin Panel ----------
def admin_panel(username):
    st.sidebar.success(f"Admin: {username}")
    if st.sidebar.button("🔓 Logout"):
        st.session_state.logged_in = False
        st.session_state.username = None
        st.session_state.role = None
        st.experimental_rerun()

    st.title("🛠️ Admin Dashboard")

    st.subheader("👥 Registered Users")
    users = cursor.execute("SELECT username, role FROM users").fetchall()
    st.dataframe(pd.DataFrame(users, columns=["Username", "Role"]))

    st.subheader("📋 Prediction Reports")
    reports = cursor.execute("SELECT * FROM reports").fetchall()
    st.dataframe(pd.DataFrame(reports, columns=[
        "Username", "Fever", "Headache", "Cough", "Fatigue", "Body Pain", "Prediction", "Timestamp"
    ]))

# ---------- Main ----------
def main():
    st.sidebar.title("🧪 Disease Predictor")

    if 'username' not in st.session_state:
        st.session_state.username = None
    if 'role' not in st.session_state:
        st.session_state.role = None
    if 'logged_in' not in st.session_state:
        st.session_state.logged_in = False

    if st.session_state.logged_in and st.session_state.username:
        if st.session_state.role == "Admin":
            admin_panel(st.session_state.username)
        elif st.session_state.role == "Patient":
            dashboard(st.session_state.username)
    else:
        username, role = login_page()
        if username:
            st.session_state.username = username
            st.session_state.role = role
            st.session_state.logged_in = True
            st.experimental_rerun()

if __name__ == "__main__":
    main()
