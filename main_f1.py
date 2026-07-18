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

# Users table
cursor.execute('''
CREATE TABLE IF NOT EXISTS users (
    username TEXT UNIQUE,
    password TEXT,
    role TEXT
)
''')

# Reports table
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

# ---------- Load & Train Model ----------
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
    st.title("🔐 Login / Register")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")
    role = st.selectbox("Role", ["Patient", "Admin"])

    col1, col2 = st.columns(2)

    # LOGIN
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

    # REGISTER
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

# ---------- Patient Dashboard ----------
def dashboard(username):
    st.sidebar.success(f"Patient: {username}")

    if st.sidebar.button("Logout"):
        st.session_state.logged_in = False
        st.rerun()

    st.title("🧠 Disease Prediction")
    st.write(f"Model Accuracy: **{model_accuracy:.2%}**")

    # Inputs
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

        # Save to DB
        cursor.execute('''
        INSERT INTO reports 
        (username, fever, headache, cough, fatigue, body_pain, prediction, timestamp)
        VALUES (?, ?, ?, ?, ?, ?, ?, datetime('now'))
        ''', (username, fever, headache, cough, fatigue, body_pain, prediction))

        conn.commit()

    # History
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

# ---------- Admin Panel ----------
def admin_panel(username):
    st.sidebar.success(f"Admin: {username}")

    if st.sidebar.button("Logout"):
        st.session_state.logged_in = False
        st.rerun()

    st.title("🛠 Admin Panel")

    # Users
    st.subheader("Users")
    users = cursor.execute("SELECT username, role FROM users").fetchall()
    st.dataframe(pd.DataFrame(users, columns=["Username", "Role"]))

    # Reports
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