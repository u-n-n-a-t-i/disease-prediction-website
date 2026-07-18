import streamlit as st

def inject_custom_css():
    st.markdown("""
    <style>

    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700&family=Space+Grotesk:wght@400;500;700&display=swap');

    /* ── HIDE STREAMLIT TOOLBAR / DEPLOY BUTTON ARTIFACTS ── */
    [data-testid="stToolbar"],
    [data-testid="stDecoration"],
    [data-testid="stStatusWidget"],
    [data-testid="stAppDeployButton"],
    #MainMenu,
    .stDeployButton,
    header[data-testid="stHeader"] > div:first-child,
    .st-emotion-cache-czk5ss,
    .st-emotion-cache-1dp5vir,
    .viewerBadge_container__1QSob,
    .styles_viewerBadge__1yB5_,
    #MainMenu, footer {
        visibility: hidden !important;
        height: 0 !important;
        min-height: 0 !important;
        display: none !important;
    }

    /* ── ROOT BACKGROUND ── */
    html, body,
    [data-testid="stApp"],
    [data-testid="stAppViewContainer"],
    [data-testid="stMain"],
    .stApp {
        background: #0d0d2b !important;
        background-color: #0d0d2b !important;
    }

    /* ── ANIMATED BACKGROUND ORBS (via pseudo, no JS) ── */
    [data-testid="stAppViewContainer"]::before {
        content: '';
        position: fixed;
        inset: 0;
        z-index: 0;
        pointer-events: none;
        background:
            radial-gradient(ellipse 60% 50% at 10% 10%, rgba(99,102,241,0.30) 0%, transparent 65%),
            radial-gradient(ellipse 50% 45% at 88% 80%, rgba(236,72,153,0.22) 0%, transparent 60%),
            radial-gradient(ellipse 40% 35% at 55% 50%, rgba(34,211,238,0.12) 0%, transparent 55%);
    }

    /* ── SIDEBAR ── */
    [data-testid="stSidebar"],
    [data-testid="stSidebarContent"] {
        background: rgba(10,10,35,0.95) !important;
        backdrop-filter: blur(20px) !important;
        border-right: 1px solid rgba(99,102,241,0.30) !important;
        box-shadow: 4px 0 40px rgba(0,0,0,0.60) !important;
    }

    /* ── HEADER ── */
    [data-testid="stHeader"] {
        background: rgba(13,13,43,0.90) !important;
        backdrop-filter: blur(16px) !important;
        border-bottom: 1px solid rgba(99,102,241,0.20) !important;
    }

    /* ── TYPOGRAPHY ── */
    h1, [data-testid="stMarkdownContainer"] h1 {
        font-family: 'Space Grotesk', sans-serif !important;
        background: linear-gradient(135deg, #a5b4fc 0%, #e879f9 50%, #67e8f9 100%) !important;
        -webkit-background-clip: text !important;
        -webkit-text-fill-color: transparent !important;
        background-clip: text !important;
        font-size: 2.2rem !important;
        font-weight: 700 !important;
    }
    h2, h3, h4, h5, h6 {
        font-family: 'Space Grotesk', sans-serif !important;
        color: #e2e8ff !important;
    }
    p, span, label,
    [data-testid="stMarkdownContainer"] p {
        font-family: 'Outfit', sans-serif !important;
        color: rgba(210, 220, 255, 0.92) !important;
    }

    /* ── INPUTS ── */
    input, textarea,
    [data-baseweb="input"] input,
    [data-baseweb="base-input"] input {
        background: rgba(255,255,255,0.08) !important;
        background-color: rgba(255,255,255,0.08) !important;
        border: 1.5px solid rgba(165,180,252,0.45) !important;
        border-radius: 12px !important;
        color: #ffffff !important;
        font-family: 'Outfit', sans-serif !important;
        font-size: 1rem !important;
        caret-color: #a5b4fc !important;
        transition: border-color 0.3s, box-shadow 0.3s !important;
    }
    input:focus, textarea:focus {
        border-color: rgba(165,180,252,0.90) !important;
        box-shadow: 0 0 0 3px rgba(99,102,241,0.30), 0 0 20px rgba(99,102,241,0.20) !important;
        outline: none !important;
        background: rgba(255,255,255,0.11) !important;
    }
    input::placeholder { color: rgba(165,180,252,0.50) !important; }

    [data-baseweb="input"], [data-baseweb="base-input"] {
        background: rgba(255,255,255,0.06) !important;
        border-radius: 12px !important;
    }

    /* ── SELECT / DROPDOWN ── */
    [data-baseweb="select"] > div {
        background: rgba(255,255,255,0.08) !important;
        border: 1.5px solid rgba(165,180,252,0.40) !important;
        border-radius: 12px !important;
        transition: border-color 0.3s, box-shadow 0.3s !important;
    }
    [data-baseweb="select"] > div:hover {
        border-color: rgba(165,180,252,0.75) !important;
        box-shadow: 0 0 18px rgba(99,102,241,0.25) !important;
    }
    [data-baseweb="select"] span,
    [data-baseweb="select"] div { color: #ffffff !important; }
    [data-baseweb="popover"] [data-baseweb="menu"],
    [data-baseweb="menu"] {
        background: rgba(14,14,42,0.98) !important;
        border: 1px solid rgba(165,180,252,0.25) !important;
        border-radius: 12px !important;
        backdrop-filter: blur(20px) !important;
    }
    [data-baseweb="menu"] li:hover,
    [data-baseweb="menu"] [aria-selected="true"] {
        background: rgba(99,102,241,0.30) !important;
    }

    /* ── SLIDERS (fixed lag & visibility) ── */
    /* Track */
    [data-testid="stSlider"] [data-baseweb="slider"] div[role="progressbar"],
    [data-testid="stSlider"] [data-baseweb="slider"] div[data-upcoming="true"] {
        height: 6px !important;
        border-radius: 99px !important;
    }

    /* Thumb — remove all transforms that cause lag */
    [data-testid="stSlider"] [data-baseweb="slider"] [role="slider"] {
        background: linear-gradient(135deg, #a5b4fc, #e879f9) !important;
        border: 2.5px solid rgba(255,255,255,0.50) !important;
        border-radius: 50% !important;
        width: 22px !important;
        height: 22px !important;
        box-shadow: 0 0 12px rgba(168,85,247,0.70), 0 0 0 4px rgba(168,85,247,0.20) !important;
        /* NO transform or transition on the thumb — this is what causes lag */
        transition: box-shadow 0.2s ease !important;
        will-change: auto !important;
    }
    [data-testid="stSlider"] [data-baseweb="slider"] [role="slider"]:hover,
    [data-testid="stSlider"] [data-baseweb="slider"] [role="slider"]:focus {
        box-shadow: 0 0 22px rgba(168,85,247,0.90), 0 0 0 6px rgba(168,85,247,0.25) !important;
        /* No scale/translateY — avoids the visual lag */
    }

    /* Slider value label */
    [data-testid="stSlider"] p,
    [data-testid="stSlider"] span {
        color: #c4b5fd !important;
        font-weight: 600 !important;
        font-family: 'Outfit', sans-serif !important;
    }

    /* ── BUTTONS ── */
    [data-testid="stButton"] > button,
    [data-testid="stFormSubmitButton"] > button,
    .stButton > button {
        position: relative !important;
        overflow: hidden !important;
        background: linear-gradient(135deg, #6366f1 0%, #a855f7 100%) !important;
        color: #fff !important;
        border: none !important;
        border-radius: 12px !important;
        padding: 0.65rem 1.8rem !important;
        font-family: 'Space Grotesk', sans-serif !important;
        font-size: 0.95rem !important;
        font-weight: 600 !important;
        letter-spacing: 0.03em !important;
        cursor: pointer !important;
        transition: transform 0.2s ease, box-shadow 0.2s ease !important;
        box-shadow: 0 4px 20px rgba(99,102,241,0.45) !important;
    }
    [data-testid="stButton"] > button:hover,
    .stButton > button:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 10px 30px rgba(99,102,241,0.60) !important;
    }
    [data-testid="stButton"] > button:active,
    .stButton > button:active {
        transform: translateY(0) scale(0.98) !important;
    }

    /* ── METRIC / INFO CARDS ── */
    [data-testid="metric-container"] {
        background: rgba(255,255,255,0.06) !important;
        border: 1px solid rgba(165,180,252,0.22) !important;
        border-radius: 16px !important;
        padding: 1.2rem 1.4rem !important;
        backdrop-filter: blur(14px) !important;
        box-shadow: 0 4px 24px rgba(0,0,0,0.35) !important;
        transition: transform 0.3s ease, box-shadow 0.3s ease !important;
    }
    [data-testid="metric-container"]:hover {
        transform: translateY(-3px) !important;
        box-shadow: 0 12px 36px rgba(99,102,241,0.28) !important;
    }

    /* ── CUSTOM .card CLASS ── */
    .card {
        background: rgba(255,255,255,0.07) !important;
        border: 1px solid rgba(165,180,252,0.20) !important;
        border-radius: 16px !important;
        padding: 1.4rem !important;
        backdrop-filter: blur(14px) !important;
        box-shadow: 0 4px 24px rgba(0,0,0,0.30) !important;
        color: #e2e8ff !important;
        margin-bottom: 16px !important;
    }
    .card h2, .card h3 { color: #c4b5fd !important; }

    /* ── ALERTS ── */
    [data-testid="stAlert"] {
        background: rgba(255,255,255,0.06) !important;
        border-radius: 12px !important;
        backdrop-filter: blur(10px) !important;
        border-left: 3px solid #6366f1 !important;
        color: #e2e8ff !important;
    }

    /* ── DATAFRAME ── */
    [data-testid="stDataFrame"] {
        border-radius: 14px !important;
        overflow: hidden !important;
        border: 1px solid rgba(165,180,252,0.18) !important;
    }

    /* ── EXPANDERS ── */
    [data-testid="stExpander"] {
        background: rgba(255,255,255,0.05) !important;
        border: 1px solid rgba(165,180,252,0.18) !important;
        border-radius: 14px !important;
        backdrop-filter: blur(12px) !important;
    }

    /* ── RADIO BUTTONS ── */
    [data-testid="stRadio"] label {
        color: rgba(210,220,255,0.90) !important;
        font-family: 'Outfit', sans-serif !important;
    }

    /* ── SCROLLBAR ── */
    ::-webkit-scrollbar { width: 5px; height: 5px; }
    ::-webkit-scrollbar-track { background: transparent; }
    ::-webkit-scrollbar-thumb {
        background: linear-gradient(180deg, #6366f1, #a855f7);
        border-radius: 99px;
    }

    /* ── FADE-IN ANIMATION ── */
    .block-container > div {
        animation: fadeUp 0.50s cubic-bezier(0.23,1,0.32,1) both !important;
    }
    .block-container > div:nth-child(1) { animation-delay: 0.05s !important; }
    .block-container > div:nth-child(2) { animation-delay: 0.10s !important; }
    .block-container > div:nth-child(3) { animation-delay: 0.15s !important; }
    .block-container > div:nth-child(4) { animation-delay: 0.20s !important; }
    .block-container > div:nth-child(5) { animation-delay: 0.25s !important; }
    @keyframes fadeUp {
        from { opacity: 0; transform: translateY(18px); }
        to   { opacity: 1; transform: translateY(0); }
    }

    </style>

    <script>
    (function hideToolbar() {
        var selectors = [
            '[data-testid="stToolbar"]',
            '[data-testid="stDecoration"]',
            '[data-testid="stStatusWidget"]',
            '[data-testid="stAppDeployButton"]',
            '.stDeployButton',
            '#MainMenu',
            'footer'
        ];
        function kill() {
            selectors.forEach(function(sel) {
                document.querySelectorAll(sel).forEach(function(el) {
                    el.style.setProperty('display','none','important');
                    el.style.setProperty('visibility','hidden','important');
                    el.style.setProperty('height','0','important');
                    el.style.setProperty('min-height','0','important');
                });
            });
        }
        kill();
        new MutationObserver(kill).observe(document.body, {childList:true, subtree:true});
        [500, 1500, 3000].forEach(function(t){ setTimeout(kill, t); });
    })();
    </script>
    """, unsafe_allow_html=True)
