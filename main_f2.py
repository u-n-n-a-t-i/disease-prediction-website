import streamlit as st
import pandas as pd
import sqlite3
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
from disease_predictor_styles import inject_custom_css

# ══════════════════════════════════════════
# PAGE CONFIG  (must be first)
# ══════════════════════════════════════════
st.set_page_config(
    page_title="Disease Predictor",
    page_icon="🩺",
    layout="centered",
    initial_sidebar_state="expanded"
)
inject_custom_css()

# ══════════════════════════════════════════
# DATABASE
# ══════════════════════════════════════════
conn   = sqlite3.connect('users.db', check_same_thread=False)
cursor = conn.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS users (
    username TEXT UNIQUE,
    password TEXT,
    role TEXT
)''')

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
)''')

conn.commit()

# ══════════════════════════════════════════
# MODEL
# ══════════════════════════════════════════
@st.cache_resource
def train_model():
    df = pd.read_csv("dataset1.csv")
    X  = df.drop("Disease", axis=1)
    y  = df["Disease"]
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)
    accuracy = accuracy_score(y_test, model.predict(X_test))
    return model, accuracy

model, model_accuracy = train_model()

# ══════════════════════════════════════════
# MEDICINE DATABASE
# ══════════════════════════════════════════
MEDICINE_DB = {
    "Flu": {
        "icon": "🤧",
        "medicines": ["Oseltamivir (Tamiflu)", "Paracetamol", "Ibuprofen", "Cetirizine"],
        "tip": "Rest, stay hydrated, avoid cold exposure. See a doctor if fever exceeds 103°F."
    },
    "Common Cold": {
        "icon": "🤒",
        "medicines": ["Paracetamol", "Cetirizine", "Dextromethorphan syrup", "Saline nasal drops"],
        "tip": "Steam inhalation helps. Drink warm fluids like ginger tea or soup."
    },
    "Dengue": {
        "icon": "🦟",
        "medicines": ["Paracetamol (avoid Aspirin/Ibuprofen)", "ORS salts", "Papaya leaf extract"],
        "tip": "Avoid NSAIDs. Monitor platelet count. Hospitalisation may be needed in severe cases."
    },
    "Malaria": {
        "icon": "🦠",
        "medicines": ["Chloroquine", "Artemisinin-based therapy (ACT)", "Paracetamol"],
        "tip": "Complete the full antimalarial course. Use mosquito nets and repellents."
    },
    "Typhoid": {
        "icon": "🌡️",
        "medicines": ["Azithromycin", "Ciprofloxacin", "Ceftriaxone (severe)", "Paracetamol"],
        "tip": "Eat soft, easily digestible food. Drink only boiled or bottled water."
    },
    "COVID-19": {
        "icon": "😷",
        "medicines": ["Paracetamol", "Vitamin C & D", "Zinc supplements", "Dexamethasone (prescribed)"],
        "tip": "Isolate immediately. Monitor SpO2 — seek emergency care if below 94%."
    },
    "Pneumonia": {
        "icon": "🫁",
        "medicines": ["Amoxicillin / Azithromycin", "Paracetamol", "Guaifenesin expectorant"],
        "tip": "Complete antibiotic course fully. Rest and stay warm. Hospitalisation may be needed."
    },
    "Bronchitis": {
        "icon": "💨",
        "medicines": ["Dextromethorphan", "Guaifenesin", "Salbutamol inhaler", "Paracetamol"],
        "tip": "Avoid smoke. Use a humidifier. Warm honey-lemon water soothes the throat."
    },
    "Gastroenteritis": {
        "icon": "🤢",
        "medicines": ["ORS (oral rehydration salts)", "Loperamide", "Ondansetron", "Probiotics"],
        "tip": "Follow BRAT diet (Banana, Rice, Applesauce, Toast). Avoid dairy temporarily."
    },
    "Migraine": {
        "icon": "🧠",
        "medicines": ["Sumatriptan", "Ibuprofen / Naproxen", "Paracetamol", "Topiramate (preventive)"],
        "tip": "Rest in a dark, quiet room. Cold compress on forehead. Avoid triggers."
    },
}

def get_medicine_info(disease):
    if disease in MEDICINE_DB:
        return MEDICINE_DB[disease]
    for key in MEDICINE_DB:
        if key.lower() in disease.lower() or disease.lower() in key.lower():
            return MEDICINE_DB[key]
    return {
        "icon": "💊",
        "medicines": ["Paracetamol (fever/pain)", "ORS (if dehydrated)", "Consult a physician"],
        "tip": "Please consult a certified doctor for accurate diagnosis and treatment."
    }

# ══════════════════════════════════════════
# HELPER — divider
# ══════════════════════════════════════════
def teal_divider():
    st.markdown("""
    <hr style="border:none; height:1px;
               background:linear-gradient(90deg, transparent, rgba(0,200,180,0.35), transparent);
               margin: 1.2rem 0;">
    """, unsafe_allow_html=True)

# ══════════════════════════════════════════
# LOGIN PAGE
# ══════════════════════════════════════════
def login_page():
    # ── Hero ──
    st.markdown("""
    <div style="text-align:center; padding: 2.5rem 0 2rem;">
        <div style="
            display:inline-flex; align-items:center; justify-content:center;
            width:72px; height:72px; border-radius:20px;
            background:linear-gradient(135deg,#00c8b4,#0078ff);
            box-shadow:0 8px 30px rgba(0,200,180,0.40);
            font-size:2rem; margin-bottom:1.2rem;">
            🩺
        </div>
        <h1 style="margin:0; letter-spacing:-0.03em;">Disease Predictor</h1>
        <p style="color:rgba(0,200,180,0.70); font-size:0.93rem; margin-top:0.5rem; font-weight:300;">
            AI-powered symptom analysis &amp; early detection
        </p>
    </div>
    """, unsafe_allow_html=True)

    # ── Stats row ──
    c1, c2, c3 = st.columns(3)
    for col, icon, val, label in [
        (c1, "🎯", f"{model_accuracy:.0%}", "Accuracy"),
        (c2, "⚡", "< 1s",  "Response"),
        (c3, "🔒", "100%",  "Private"),
    ]:
        col.markdown(f"""
        <div style="
            text-align:center; padding:0.9rem 0.5rem;
            background:rgba(0,200,180,0.06);
            border:1px solid rgba(0,200,180,0.14);
            border-radius:12px;">
            <div style="font-size:1.4rem;">{icon}</div>
            <div style="font-size:1.15rem; font-weight:700; color:#00c8b4; font-family:'Syne',sans-serif;">{val}</div>
            <div style="font-size:0.75rem; color:rgba(200,230,225,0.55);">{label}</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Login / Register tabs ──
    tab_login, tab_register = st.tabs(["  🔑  Login  ", "  📝  Register  "])

    with tab_login:
        st.markdown("<br>", unsafe_allow_html=True)
        username = st.text_input("Username", key="login_user", placeholder="Enter your username")
        password = st.text_input("Password", key="login_pass", type="password", placeholder="Enter your password")
        role     = st.selectbox("Role", ["Patient", "Admin"], key="login_role")
        st.markdown("<br>", unsafe_allow_html=True)

        col1, col2 = st.columns(2)
        with col1:
            if st.button("Login", use_container_width=True, key="btn_login"):
                result = cursor.execute(
                    "SELECT * FROM users WHERE username=? AND password=? AND role=?",
                    (username, password, role)
                ).fetchone()
                if result:
                    st.session_state.logged_in = True
                    st.session_state.username  = username
                    st.session_state.role      = role
                    st.success("Login successful")
                    st.rerun()
                else:
                    st.error("Invalid credentials")

    with tab_register:
        st.markdown("<br>", unsafe_allow_html=True)
        username_r = st.text_input("Username", key="reg_user", placeholder="Pick a username")
        password_r = st.text_input("Password", key="reg_pass", type="password", placeholder="At least 6 characters")
        role_r     = st.selectbox("Role", ["Patient", "Admin"], key="reg_role")
        st.markdown("<br>", unsafe_allow_html=True)

        col1, col2 = st.columns(2)
        with col1:
            if st.button("Register", use_container_width=True, key="btn_register"):
                if not username_r or not password_r:
                    st.warning("Please fill in all fields.")
                else:
                    try:
                        cursor.execute("INSERT INTO users VALUES (?, ?, ?)", (username_r, password_r, role_r))
                        conn.commit()
                        st.success("Registered successfully")
                    except:
                        st.error("Username already exists")

    st.markdown("""
    <p style="text-align:center; font-size:0.73rem; color:rgba(0,200,180,0.30); margin-top:2rem;">
        ⚠️ For educational purposes only — not a substitute for professional medical advice.
    </p>
    """, unsafe_allow_html=True)

# ══════════════════════════════════════════
# PATIENT DASHBOARD
# ══════════════════════════════════════════
def dashboard(username):

    # ── Sidebar ──
    with st.sidebar:
        st.markdown(f"""
        <div style="
            background:rgba(0,200,180,0.08);
            border:1px solid rgba(0,200,180,0.18);
            border-radius:14px;
            padding:1rem 1.1rem;
            margin-bottom:1.4rem;
            text-align:center;">
            <div style="font-size:2rem;">👤</div>
            <div style="font-weight:700; font-size:1rem; color:#e8f4f2; font-family:'Syne',sans-serif;">
                {username}
            </div>
            <div style="
                display:inline-block; margin-top:5px;
                background:rgba(0,200,180,0.18);
                border-radius:99px; padding:2px 12px;
                font-size:0.75rem; color:#00c8b4;">
                Patient
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown(f"""
        <div style="
            background:rgba(0,120,255,0.08);
            border:1px solid rgba(0,120,255,0.18);
            border-radius:12px;
            padding:0.75rem 1rem;
            text-align:center;
            margin-bottom:1.4rem;">
            <div style="font-size:0.72rem; color:rgba(0,180,255,0.60);">MODEL ACCURACY</div>
            <div style="font-size:1.5rem; font-weight:800; color:#3b9eff;
                        font-family:'Syne',sans-serif;">{model_accuracy:.2%}</div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("**Navigate**")
        if st.sidebar.button("Logout"):
            st.session_state.logged_in = False
            st.rerun()

    # ── Main ──
    st.title("🧠 Disease Prediction")

    st.markdown(f"""
    <div style="
        display:flex; align-items:center; gap:10px;
        background:rgba(0,200,180,0.07);
        border:1px solid rgba(0,200,180,0.18);
        border-radius:12px; padding:0.75rem 1.1rem;
        margin-bottom:1.5rem;">
        <span style="font-size:1.1rem;">📊</span>
        <span style="color:rgba(200,230,225,0.75); font-size:0.88rem;">
            Model Accuracy: <strong style="color:#00c8b4;">{model_accuracy:.2%}</strong>
            &nbsp;·&nbsp; Logged in as <strong style="color:#e8f4f2;">{username}</strong>
        </span>
    </div>
    """, unsafe_allow_html=True)

    teal_divider()
    st.markdown("### 🩺 Enter Your Symptoms")
    st.markdown("""<p style="font-size:0.83rem; color:rgba(200,230,225,0.50); margin-top:-0.5rem; margin-bottom:1rem;">
        Rate each symptom on a scale of 0–10 (0 = none, 10 = severe)
    </p>""", unsafe_allow_html=True)

    fever     = st.slider("🌡️  Fever (°F)",  96.0, 106.0, 98.6)
    headache  = st.slider("🤕  Headache",     0.0,  10.0,  5.0)
    cough     = st.slider("😷  Cough",        0.0,  10.0,  5.0)
    fatigue   = st.slider("😴  Fatigue",      0.0,  10.0,  5.0)
    body_pain = st.slider("💢  Body Pain",    0.0,  10.0,  5.0)

    st.markdown("<br>", unsafe_allow_html=True)

    if st.button("Predict", use_container_width=True):
        input_df   = pd.DataFrame([{
            "Fever": fever, "Headache": headache,
            "Cough": cough, "Fatigue": fatigue, "Body_Pain": body_pain
        }])
        prediction = model.predict(input_df)[0]
        st.success(f"Predicted Disease: {prediction}")

        cursor.execute('''
        INSERT INTO reports
        (username, fever, headache, cough, fatigue, body_pain, prediction, timestamp)
        VALUES (?, ?, ?, ?, ?, ?, ?, datetime('now'))
        ''', (username, fever, headache, cough, fatigue, body_pain, prediction))
        conn.commit()

        # ── Medicine suggestions ──
        teal_divider()
        med = get_medicine_info(prediction)
        st.markdown(f"### {med['icon']}  Suggested Medicines for **{prediction}**")
        st.markdown("""<p style="font-size:0.80rem; color:rgba(255,160,130,0.75); margin:-0.4rem 0 1rem;">
            ⚠️ General suggestions only — always consult a licensed doctor before taking any medication.
        </p>""", unsafe_allow_html=True)

        cols = st.columns(len(med["medicines"]))
        for i, med_name in enumerate(med["medicines"]):
            with cols[i]:
                st.markdown(f"""
                <div class="med-card" style="text-align:center;">
                    <div style="font-size:1.6rem; margin-bottom:6px;">💊</div>
                    <div style="font-size:0.82rem; color:#00c8b4; font-weight:500; line-height:1.4;">
                        {med_name}
                    </div>
                </div>
                """, unsafe_allow_html=True)

        st.markdown(f"""
        <div class="med-card" style="border-left:3px solid #00c8b4; margin-top:0.6rem;">
            <span style="font-size:0.85rem; color:rgba(0,200,180,0.70);">💡 Health Tip</span><br>
            <span style="font-size:0.92rem; color:#e8f4f2;">{med['tip']}</span>
        </div>
        """, unsafe_allow_html=True)

    # ── History ──
    teal_divider()
    st.subheader("📁 History")

    data = cursor.execute('''
    SELECT fever, headache, cough, fatigue, body_pain, prediction, timestamp
    FROM reports WHERE username=? ORDER BY timestamp DESC
    ''', (username,)).fetchall()

    if data:
        df = pd.DataFrame(data, columns=[
            "Fever", "Headache", "Cough", "Fatigue", "Body Pain", "Prediction", "Time"
        ])
        st.dataframe(df, use_container_width=True)

        # ── Individual report download ──
        st.markdown("**⬇️ Download a specific report:**")
        labels = [f"#{i+1}  ·  {r[6]}  ·  {r[5]}" for i, r in enumerate(data)]
        chosen = st.selectbox("Select report", labels, key="report_select", label_visibility="collapsed")
        idx    = labels.index(chosen)
        row    = data[idx]
        single_df = pd.DataFrame([{
            "Fever": row[0], "Headache": row[1], "Cough": row[2],
            "Fatigue": row[3], "Body Pain": row[4],
            "Prediction": row[5], "Time": row[6]
        }])

        c1, c2 = st.columns(2)
        with c1:
            st.download_button(
                "⬇️  Download Selected",
                data=single_df.to_csv(index=False).encode(),
                file_name=f"{username}_report_{idx+1}.csv",
                mime="text/csv",
                use_container_width=True
            )
        with c2:
            st.download_button(
                "⬇️  Download All",
                data=df.to_csv(index=False).encode(),
                file_name=f"{username}_all_reports.csv",
                mime="text/csv",
                use_container_width=True
            )
    else:
        st.info("No records found")

# ══════════════════════════════════════════
# ADMIN PANEL
# ══════════════════════════════════════════
def admin_panel(username):

    with st.sidebar:
        st.markdown(f"""
        <div style="
            background:rgba(0,120,255,0.10);
            border:1px solid rgba(0,120,255,0.22);
            border-radius:14px;
            padding:1rem 1.1rem;
            margin-bottom:1.4rem;
            text-align:center;">
            <div style="font-size:2rem;">🛠️</div>
            <div style="font-weight:700; font-size:1rem; color:#e8f4f2; font-family:'Syne',sans-serif;">
                {username}
            </div>
            <div style="
                display:inline-block; margin-top:5px;
                background:rgba(0,120,255,0.20);
                border-radius:99px; padding:2px 12px;
                font-size:0.75rem; color:#3b9eff;">
                Admin
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("**Admin Panel**")
        if st.sidebar.button("Logout"):
            st.session_state.logged_in = False
            st.rerun()

    st.title("🛠  Admin Panel")
    teal_divider()

    st.subheader("Users")
    users = cursor.execute("SELECT username, role FROM users").fetchall()
    st.dataframe(pd.DataFrame(users, columns=["Username", "Role"]), use_container_width=True)

    teal_divider()

    st.subheader("Reports")
    reports = cursor.execute("SELECT * FROM reports").fetchall()
    if reports:
        rdf = pd.DataFrame(reports, columns=[
            "Username", "Fever", "Headache", "Cough",
            "Fatigue", "Body Pain", "Prediction", "Time"
        ])
        st.dataframe(rdf, use_container_width=True)

        st.markdown("**⬇️ Download a specific report:**")
        labels  = [f"#{i+1}  ·  {r[0]}  ·  {r[8]}  ·  {r[6]}" for i, r in enumerate(reports)]
        chosen  = st.selectbox("Select report", labels, key="admin_report_select", label_visibility="collapsed")
        idx     = labels.index(chosen)
        row     = reports[idx]
        s_df    = pd.DataFrame([{
            "Username": row[0], "Fever": row[1], "Headache": row[2], "Cough": row[3],
            "Fatigue": row[4], "Body Pain": row[5], "Prediction": row[6], "Time": row[7]
        }])
        c1, c2 = st.columns(2)
        with c1:
            st.download_button(
                "⬇️  Download Selected",
                data=s_df.to_csv(index=False).encode(),
                file_name=f"report_{idx+1}.csv",
                mime="text/csv",
                use_container_width=True
            )
        with c2:
            st.download_button(
                "⬇️  Download All",
                data=rdf.to_csv(index=False).encode(),
                file_name="all_reports.csv",
                mime="text/csv",
                use_container_width=True
            )
    else:
        st.info("No reports yet.")

# ══════════════════════════════════════════
# MAIN
# ══════════════════════════════════════════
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