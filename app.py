import streamlit as st
from model.predict import predict_email, get_model_info

st.set_page_config(
    page_title="MailGuard AI",
    page_icon="📧",
    layout="centered"
)
## 🏳️🏴⛅☁️
# -------------------- Theme Switch --------------------

if "dark_mode" not in st.session_state:
    st.session_state.dark_mode = True

st.markdown("""
<style>
div[data-testid="stButton"] {
    position: relative;
    z-index: 9999;
}

div[data-testid="stButton"] button {
    cursor: pointer !important;
    pointer-events: auto !important;
    border-radius: 12px;
    font-weight: 600;
}
</style>
""", unsafe_allow_html=True)

_, theme_column = st.columns([4, 1])

with theme_column:
    if st.session_state.dark_mode:
        label = "🌕 Light Mode"
    else:
        label = "🌑 Dark Mode"

    if st.button(label, key="theme_switch", use_container_width=True):
        st.session_state.dark_mode = not st.session_state.dark_mode
        st.rerun()

# Theme colors
if st.session_state.dark_mode:
    theme = {
        "background": "linear-gradient(135deg, #101827, #17172d, #14243a)",
        "text": "#e5edff",
        "muted": "#a1aec5",
        "heading": "#a9caff",
        "form": "rgba(27, 39, 59, .94)",
        "border": "#35445f",
        "input": "#172337",
        "input_border": "#40516d",
        "input_text": "#edf4ff",
        "label": "#dce8ff",
        "footer": "#8493ad",
        "expander": "#1b293e",
        "safe_bg": "#153b30",
        "safe_text": "#8ce0b4",
        "safe_border": "#28664e",
        "spam_bg": "#43252b",
        "spam_text": "#ffb2b2",
        "spam_border": "#82434a",
        "info_bg": "#1b304b",
        "info_text": "#c9ddff",
        "shadow": "rgba(0, 0, 0, .25)"
    }
else:
    theme = {
        "background": "linear-gradient(135deg, #edf5ff, #f3efff, #eef7ff)",
        "text": "#24456f",
        "muted": "#64748b",
        "heading": "#24569b",
        "form": "rgba(255, 255, 255, .94)",
        "border": "#e0e9f7",
        "input": "#fbfdff",
        "input_border": "#dce6f3",
        "input_text": "#24456f",
        "label": "#24456f",
        "footer": "#8996aa",
        "expander": "#ffffff",
        "safe_bg": "#e8f7ef",
        "safe_text": "#197044",
        "safe_border": "#b6e3c8",
        "spam_bg": "#fff0ef",
        "spam_text": "#a52d35",
        "spam_border": "#f2c2c0",
        "info_bg": "#edf5ff",
        "info_text": "#24456f",
        "shadow": "rgba(40, 75, 121, .08)"
    }

# -------------------- Theme Variables --------------------

st.markdown(f"""
<style>
:root {{
    --blue: #2865b5;
    --purple: #7158c9;

    --app-background: {theme["background"]};
    --text-color: {theme["text"]};
    --muted-color: {theme["muted"]};
    --heading-color: {theme["heading"]};

    --form-background: {theme["form"]};
    --border-color: {theme["border"]};

    --input-background: {theme["input"]};
    --input-border: {theme["input_border"]};
    --input-text: {theme["input_text"]};
    --label-color: {theme["label"]};

    --footer-color: {theme["footer"]};
    --expander-background: {theme["expander"]};

    --safe-background: {theme["safe_bg"]};
    --safe-text: {theme["safe_text"]};
    --safe-border: {theme["safe_border"]};

    --spam-background: {theme["spam_bg"]};
    --spam-text: {theme["spam_text"]};
    --spam-border: {theme["spam_border"]};

    --info-background: {theme["info_bg"]};
    --info-text: {theme["info_text"]};

    --shadow: {theme["shadow"]};
}}

@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {{
    font-family: 'Poppins', sans-serif;
}}

.stApp {{
    background: var(--app-background);
    color: var(--text-color);
    overflow-x: hidden;
    transition: background .3s ease, color .3s ease;
}}

/* Application content */

[data-testid="stMainBlockContainer"] {{
    position: relative;
    z-index: 2;
    max-width: 780px;
    padding-top: 1.5rem;
}}

[data-testid="stHeader"] {{
    background: transparent;
}}

/* Theme toggle */

[data-testid="stToggle"] label {{
    color: var(--text-color) !important;
    font-weight: 600;
}}

/* Floating background */

.mailguard-scene {{
    position: fixed;
    inset: 0;
    width: 100%;
    height: 100%;
    overflow: hidden;
    pointer-events: none;
    z-index: 0;
    user-select: none;
}}

.float-item {{
    position: absolute;
    display: block;
    opacity: .20;
    filter: drop-shadow(0 8px 12px rgba(64, 105, 170, .15));
    will-change: transform;
}}

/* Envelopes */
.envelope {{
    font-size: 42px;
    animation: floatEnvelope 13s ease-in-out infinite;
}}

.e1 {{ left: 7%; top: 17%; animation-delay: -2s; }}
.e2 {{ left: 82%; top: 25%; font-size: 55px; animation-delay: -7s; }}
.e3 {{ left: 16%; top: 76%; font-size: 34px; animation-delay: -5s; }}
.e4 {{ left: 88%; top: 75%; font-size: 38px; animation-delay: -10s; }}
.e5 {{ left: 48%; top: 10%; font-size: 30px; animation-delay: -4s; }}
.e6 {{ left: 67%; top: 88%; font-size: 46px; animation-delay: -8s; }}

/* Floating paper */

.paper {{
    font-size: 28px;
    animation: floatPaper 19s linear infinite;
}}

.p1 {{ left: 31%; top: 100%; animation-delay: -4s; }}
.p2 {{ left: 72%; top: 100%; animation-delay: -12s; }}
.p3 {{ left: 55%; top: 100%; animation-delay: -8s; }}

/* Glowing particles */

.particle {{
    width: 8px;
    height: 8px;
    border-radius: 50%;
    background: #83aaff;
    box-shadow: 0 0 18px 5px rgba(131, 170, 255, .45);
    animation: particleGlow 4s ease-in-out infinite;
}}

.d1 {{ left: 24%; top: 28%; }}
.d2 {{ left: 75%; top: 55%; animation-delay: -2s; }}
.d3 {{ left: 90%; top: 13%; animation-delay: -1s; }}
.d4 {{ left: 43%; top: 83%; animation-delay: -3s; }}
.d5 {{ left: 10%; top: 55%; animation-delay: -1.5s; }}

/* Shield */

.shield {{
    right: 9%;
    bottom: 12%;
    font-size: 52px;
    opacity: .12;
    animation: shieldFloat 9s ease-in-out infinite;
}}

/* Animations */

@keyframes floatEnvelope {{
    0%, 100% {{ transform: translate3d(0, 0, 0) rotate(-9deg); }}
    25% {{ transform: translate3d(15px, -22px, 0) rotate(3deg); }}
    50% {{ transform: translate3d(-8px, -38px, 0) rotate(10deg); }}
    75% {{ transform: translate3d(-18px, -15px, 0) rotate(-3deg); }}
}}

@keyframes floatPaper {{
    0% {{
        transform: translateY(0) rotate(0deg);
        opacity: 0;
    }}
    12% {{ opacity: .17; }}
    85% {{ opacity: .17; }}
    100% {{
        transform: translateY(-115vh) rotate(300deg);
        opacity: 0;
    }}
}}

@keyframes particleGlow {{
    0%, 100% {{
        opacity: .2;
        transform: scale(.7);
    }}
    50% {{
        opacity: .9;
        transform: scale(1.5);
    }}
}}

@keyframes shieldFloat {{
    0%, 100% {{ transform: translateY(0) rotate(-5deg); }}
    50% {{ transform: translateY(-28px) rotate(5deg); }}
}}

@keyframes resultAppear {{
    from {{
        opacity: 0;
        transform: translateY(12px);
    }}
    to {{
        opacity: 1;
        transform: translateY(0);
    }}
}}

/* Header */

.hero {{
    text-align: center;
    padding: 15px 0 28px;
}}

.hero h1 {{
    color: var(--heading-color);
    font-size: 38px;
    font-weight: 800;
    margin: 0 0 5px;
}}

.hero p {{
    color: var(--muted-color);
    font-size: 14px;
    margin: 0;
}}

/* Streamlit headings and text */

h1, h2, h3, p, label, .stMarkdown, .stCaption {{
    color: var(--text-color);
}}

[data-testid="stSubheader"] {{
    color: var(--heading-color);
}}

/* Form */

div[data-testid="stForm"] {{
    background: var(--form-background);
    padding: 25px;
    border-radius: 20px;
    border: 1px solid var(--border-color);
    box-shadow: 0 10px 30px var(--shadow);
    backdrop-filter: blur(8px);
}}

.stTextInput label,
.stTextArea label {{
    color: var(--label-color) !important;
    font-weight: 600;
}}

.stTextInput input,
.stTextArea textarea {{
    border-radius: 12px;
    background: var(--input-background) !important;
    border: 1px solid var(--input-border) !important;
    color: var(--input-text) !important;
}}

.stTextInput input::placeholder,
.stTextArea textarea::placeholder {{
    color: var(--muted-color) !important;
}}

/* Submit button */

[data-testid="stFormSubmitButton"] button {{
    background: linear-gradient(90deg, var(--blue), var(--purple));
    color: white !important;
    border: none;
    border-radius: 12px;
    min-height: 48px;
    font-weight: 700;
    transition: transform .25s ease, box-shadow .25s ease;
}}

[data-testid="stFormSubmitButton"] button:hover {{
    transform: translateY(-2px);
    box-shadow: 0 8px 18px rgba(75, 99, 180, .25);
}}
/* Result cards */

.result-card {{
    padding: 25px;
    border-radius: 18px;
    text-align: center;
    margin-top: 20px;
    animation: resultAppear .45s ease-out;
}}

.result-card h2 {{
    font-size: 26px;
    margin: 5px 0;
}}

.result-card p {{
    font-size: 14px;
    margin-bottom: 0;
}}

.safe {{
    background: var(--safe-background);
    color: var(--safe-text);
    border: 1px solid var(--safe-border);
}}

.safe h2, .safe p {{
    color: var(--safe-text);
}}

.spam {{
    background: var(--spam-background);
    color: var(--spam-text);
    border: 1px solid var(--spam-border);
}}

.spam h2, .spam p {{
    color: var(--spam-text);
}}

/* Metrics and information */

[data-testid="stMetricLabel"],
[data-testid="stMetricValue"] {{
    color: var(--text-color) !important;
}}

[data-testid="stAlert"] {{
    background: var(--info-background);
    color: var(--info-text);
    border-radius: 12px;
}}

[data-testid="stAlert"] p {{
    color: var(--info-text) !important;
}}

/* Expander */

[data-testid="stExpander"] {{
    background: var(--expander-background);
    border: 1px solid var(--border-color);
    border-radius: 12px;
}}

[data-testid="stExpander"] summary,
[data-testid="stExpander"] summary p {{
    color: var(--text-color) !important;
}}

/* Footer */

.footer {{
    text-align: center;
    color: var(--footer-color);
    font-size: 12px;
    margin-top: 35px;
    padding-bottom: 20px;
}}

/* Mobile */

@media (max-width: 600px) {{
    [data-testid="stMainBlockContainer"] {{
        padding: 1rem 1rem 0;
    }}

    .hero h1 {{
        font-size: 30px;
    }}

    .envelope {{
        font-size: 30px;
    }}

    .shield {{
        font-size: 38px;
    }}

    div[data-testid="stForm"] {{
        padding: 17px;
    }}
}}

/* Accessibility */

@media (prefers-reduced-motion: reduce) {{
    .float-item,
    .result-card {{
        animation: none !important;
    }}
}}
</style>
""", unsafe_allow_html=True)


# -------------------- Floating Background HTML --------------------

st.html("""
<div class="mailguard-scene" aria-hidden="true">

    <span class="float-item envelope e1">✉️</span>
    <span class="float-item envelope e2">📨</span>
    <span class="float-item envelope e3">📩</span>
    <span class="float-item envelope e4">✉️</span>
    <span class="float-item envelope e5">📧</span>
    <span class="float-item envelope e6">📨</span>

    <span class="float-item paper p1">📄</span>
    <span class="float-item paper p2">📃</span>
    <span class="float-item paper p3">📑</span>

    <span class="float-item particle d1"></span>
    <span class="float-item particle d2"></span>
    <span class="float-item particle d3"></span>
    <span class="float-item particle d4"></span>
    <span class="float-item particle d5"></span>

    <span class="float-item shield">🛡️</span>

</div>
""")


# -------------------- Header --------------------

st.html("""
<div class="hero">
    <h1>📧 MailGuard AI</h1>
    <p>Your inbox. Your safety. Let's check that email!</p>
</div>
""")


# -------------------- Email Form --------------------

st.subheader("Let's check your email")

with st.form("email_form"):
    subject = st.text_input(
        "Email Subject",
        placeholder="What's this email about?"
    )

    body = st.text_area(
        "Email Message",
        placeholder="Paste your email here...",
        height=190
    )

    submitted = st.form_submit_button(
        "🔼 Check My Email",
        use_container_width=True
    )


# -------------------- Prediction --------------------

if submitted:
    try:
        with st.spinner("📨 Reading your email... Just a moment!"):
            result = predict_email(subject, body)

        if str(result.label).lower() == "spam":
            st.html("""
            <div class="result-card spam">
                <div style="font-size:42px;">⚠️</div>
                <h2>Watch Out!</h2>
                <p>This email looks like spam. Be careful!</p>
            </div>
            """)
        else:
            st.html("""
            <div class="result-card safe">
                <div style="font-size:42px;">🛡️</div>
                <h2>Looks Safe!</h2>
                <p>This email looks legitimate. Stay smart!</p>
            </div>
            """)

        if result.confidence is not None:
            st.metric(
                "Model Confidence",
                f"{result.confidence:.1%}"
            )

        st.caption(
            "This is an AI prediction, not a safety guarantee. "
            "Always be careful with unexpected emails."
        )

        st.info(
            "This check uses the email subject and message only. "
            "Links and sender details are not analyzed."
        )

    except (TypeError, ValueError) as error:
        st.warning(str(error))

    except (FileNotFoundError, RuntimeError) as error:
        st.error(str(error))


# -------------------- About --------------------

with st.expander("About MailGuard AI"):
    st.write(
        "MailGuard AI uses machine learning to classify emails "
        "as Spam or Legitimate based on their subject and message."
    )

    st.caption("Sender details and links are not analyzed.")

    try:
        info = get_model_info()

        if info.get("model_name"):
            st.caption(f"Model: {info['model_name']}")

        if info.get("dataset"):
            st.caption(f"Training dataset: {info['dataset']}")

    except (FileNotFoundError, RuntimeError):
        st.caption("Model information is currently unavailable.")


# -------------------- Footer --------------------

st.html("""
<div class="footer">
    Made to keep your inbox smarter ♾️
</div>
""")