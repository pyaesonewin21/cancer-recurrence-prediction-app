import base64
from pathlib import Path

import streamlit as st

# =========================================================
# 1. PAGE SETTINGS
# =========================================================
# Main khin project folder
PROJECT_DIR = Path(__file__).resolve().parent.parent

# Logo location
LOGO_PATH = PROJECT_DIR / "assets" / "recurcheckicon.png"

# Use the logo as the page icon only when the file exists.
PAGE_ICON = LOGO_PATH if Path(LOGO_PATH).exists() else None
st.set_page_config(
    page_title="RecurCheck",
    page_icon=LOGO_PATH,
    layout="wide",
    initial_sidebar_state="collapsed"
)

# =========================================================
# 2. FINAL MODEL RESULTS
# These values match the final tuned model in the notebook.
# =========================================================
MODEL_ACCURACY = "93.2%"
MODEL_RECALL = "90.7%"
MODEL_ROC_AUC = "98.2%"

# =========================================================
# 3. PAGE STYLE
# =========================================================
st.markdown("""
<style>
    @import url(
        'https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Poppins:wght@600;700;800&display=swap'
    );

    .stApp {
        background:
            radial-gradient(circle at 90% 5%, rgba(105, 198, 209, 0.12), transparent 25%),
            #F7FBFC;
        color: #19323C;
        font-family: "Inter", sans-serif;
    }

    .block-container {
        max-width: 1220px;
        padding-top: 1.4rem;
        padding-bottom: 3rem;
    }

    [data-testid="stSidebar"],
    [data-testid="collapsedControl"] {
        display: none;
    }

    #MainMenu {
        visibility: hidden;
    }

    footer {
        visibility: hidden;
    }

    header[data-testid="stHeader"] {
        background: transparent;
    }

    h1, h2, h3 {
        font-family: "Poppins", sans-serif !important;
        color: #163E4A !important;
    }

    /* Navigation */
    .brand-box {
        display: flex;
        align-items: center;
        gap: 15px;
        padding-top: 2px;
        min-height: 58px;
    }

    .brand-image {
        width: 45px;
        height: 45px;
        object-fit: contain;
        flex-shrink: 0;
        image-rendering: auto;
    }

    .brand-text {
        display: flex;
        flex-direction: column;
        justify-content: center;
        min-width: 0;
    }

    .brand-name {
        color: #174B58;
        font-family: "Poppins", sans-serif;
        font-size: 27px;
        font-weight: 800;
        line-height: 1.05;
        margin: 0;
    }

    

    [data-testid="stPageLink"] a {
        background: white;
        border: 1px solid #DCEBED;
        border-radius: 12px;
        color: #285B66;
        font-weight: 700;
        padding: 10px 17px;
        text-decoration: none;
        justify-content: center;
        min-height: 44px;
        box-shadow: 0 5px 14px rgba(30, 87, 99, 0.06);
        transition: 0.18s ease;
    }

    [data-testid="stPageLink"] a:hover {
        background: #EAF7F8;
        border-color: #78C9D2;
        color: #174B58;
        transform: translateY(-1px);
    }

    [data-testid="stPageLink"] a[aria-current="page"] {
        background: #EAF7F8;
        border-color: #69C6D1;
        color: #174B58;
        box-shadow: 0 7px 18px rgba(40, 124, 140, 0.12);
    }

    /* Unified hero */
    /*
    The key placed on the Streamlit container gives this hero a stable CSS
    class. This restores the generous padding, rounded corners and deep soft
    shadow used by the previous hero card.
    */
    .st-key-hero_container {
        background:
            radial-gradient(
                circle at 88% 14%,
                rgba(255, 255, 255, 0.92),
                transparent 24%
            ),
            linear-gradient(
                120deg,
                #FFFFFF 0%,
                #F1FBFC 58%,
                #DDF4F6 100%
            ) !important;
        border: 1px solid #D8EBEE !important;
        border-radius: 30px !important;
        padding: 55px !important;
        margin-top: 12px;
        overflow: hidden;
        box-shadow: 0 24px 60px rgba(31, 91, 104, 0.13) !important;
    }

    /* Prevent an inner Streamlit wrapper from adding a second border. */
    .st-key-hero_container
    div[data-testid="stVerticalBlockBorderWrapper"] {
        border: none !important;
        padding: 0 !important;
        background: transparent !important;
        box-shadow: none !important;
    }

    .hero-title {
        color: #153E49;
        font-family: "Poppins", sans-serif;
        font-size: clamp(42px, 4vw, 40px);
        font-weight: 800;
        line-height: 1.08;
        letter-spacing: -1.4px;
        max-width: 680px;
        margin: 0 0 20px 0;
    }

    .hero-text {
        color: #4F6870;
        font-size: 18px;
        line-height: 1.7;
        max-width: 650px;
        margin-bottom: 22px;
    }

    .hero-safety-note {
        margin-top: 18px;
        padding: 12px 15px;
        background: rgba(255, 255, 255, 0.62);
        border: 1px solid #C7DDE1;
        border-radius: 11px;
        color: #35545D;
        font-size: 13px;
        line-height: 1.55;
    }

    .hero-safety-note strong {
        color: #174B58;
        font-weight: 700;
    }

    .feature-heading {
        color: #6A8188;
        font-size: 12px;
        font-weight: 800;
        letter-spacing: 1px;
        margin-bottom: 8px;
    }

    .feature-title {
        color: #174B58;
        font-family: "Poppins", sans-serif;
        font-size: 27px;
        font-weight: 700;
        line-height: 1.25;
        margin-bottom: 18px;
    }

    .feature-grid {
        display: grid;
        grid-template-columns: repeat(2, minmax(0, 1fr));
        gap: 13px;
    }

    .feature-item {
        background: rgba(255, 255, 255, 0.78);
        border: 1px solid #D7E8EB;
        border-radius: 16px;
        padding: 16px;
        min-height: 128px;
    }

    .feature-item-title {
        color: #174B58;
        font-size: 15px;
        font-weight: 800;
        margin-bottom: 7px;
    }

    .feature-item-text {
        color: #587078;
        font-size: 13px;
        line-height: 1.5;
    }

    /* Buttons */
    .stButton > button {
        background: linear-gradient(135deg, #69C6D1, #287C8C);
        color: white !important;
        border: none;
        border-radius: 13px;
        min-height: 52px;
        padding: 0 24px;
        font-size: 16px;
        font-weight: 700;
        box-shadow: 0 10px 22px rgba(40, 124, 140, 0.23);
        transition: 0.18s ease;
    }

    .stButton > button:hover {
        color: white !important;
        border: none;
        transform: translateY(-2px);
        box-shadow: 0 14px 28px rgba(40, 124, 140, 0.28);
    }


    .stButton > button:disabled {
        background: #E4ECEE !important;
        color: #91A1A6 !important;
        box-shadow: none !important;
        transform: none !important;
        cursor: not-allowed;
    }

    /* Section headings */
    .section-heading {
        text-align: center;
        margin-top: 72px;
        margin-bottom: 10px;
        color: #163E4A;
        font-family: "Poppins", sans-serif;
        font-size: 35px;
        font-weight: 800;
    }

    .section-intro {
        text-align: center;
        color: #71838A;
        font-size: 16px;
        line-height: 1.7;
        max-width: 720px;
        margin: 0 auto 30px;
    }

    .info-card {
        background: white;
        border: 1px solid #DFECEE;
        border-radius: 22px;
        padding: 28px;
        min-height: 215px;
        box-shadow: 0 12px 32px rgba(26, 83, 95, 0.07);
        transition: 0.18s ease;
    }

    .info-card:hover {
        transform: translateY(-4px);
        box-shadow: 0 17px 38px rgba(26, 83, 95, 0.11);
    }

    .card-number {
        width: 42px;
        height: 42px;
        border-radius: 13px;
        background: #DDF3F5;
        color: #267987;
        display: flex;
        align-items: center;
        justify-content: center;
        font-family: "Poppins", sans-serif;
        font-weight: 800;
        margin-bottom: 20px;
    }

    .card-title {
        color: #174B58;
        font-family: "Poppins", sans-serif;
        font-size: 19px;
        font-weight: 700;
        margin-bottom: 10px;
    }

    .card-text {
        color: #687D84;
        font-size: 15px;
        line-height: 1.65;
    }

    .metric-card {
        background: white;
        border: 1px solid #DFECEE;
        border-top: 5px solid #69C6D1;
        border-radius: 20px;
        padding: 29px 20px;
        text-align: center;
        box-shadow: 0 12px 30px rgba(26, 83, 95, 0.07);
        transition: 0.18s ease;
    }

    .metric-card:hover {
        transform: translateY(-3px);
    }

    .metric-value {
        color: #174B58;
        font-family: "Poppins", sans-serif;
        font-size: 39px;
        font-weight: 800;
        margin-bottom: 5px;
    }

    .metric-label {
        color: #6E8289;
        font-size: 14px;
        font-weight: 700;
    }

    

    

    @media (max-width: 800px) {
        .st-key-hero_container {
            padding: 32px 26px !important;
            border-radius: 24px !important;
        }

        .hero-title {
            font-size: 39px;
        }

        .feature-grid {
            grid-template-columns: 1fr;
        }

        .block-container {
            padding-left: 1rem;
            padding-right: 1rem;
        }
    }
</style>
""", unsafe_allow_html=True)

# =========================================================
# 4. TOP NAVIGATION
# =========================================================
def get_logo_data_uri(image_path):
    """Return the logo as a browser-ready image source when available."""
    try:
        image_bytes = Path(image_path).read_bytes()
        encoded_image = base64.b64encode(image_bytes).decode("utf-8")
        return f"data:image/png;base64,{encoded_image}"

    except (FileNotFoundError, OSError):
        return None


logo_data_uri = get_logo_data_uri(LOGO_PATH)

brand_logo_html = (
    f'<img class="brand-image" src="{logo_data_uri}" '
    f'alt="RecurCheck logo">'
    if logo_data_uri
    else ""
)

brand_col, home_col, prediction_col = st.columns([5.5, 1, 1.4])

with brand_col:
    st.markdown(
        f"""
<div class="brand-box">
{brand_logo_html}
<div class="brand-text">
<div class="brand-name">RecurCheck</div>
</div>
</div>
""",
        unsafe_allow_html=True
    )

with home_col:
    st.page_link("home.py", label="Home")

with prediction_col:
    st.page_link("pages/1_Predict_Recurrence.py", label="Prediction")

st.write("")
# =========================================================
# 5. HERO SECTION
# =========================================================
with st.container(
    key="hero_container"
):
    hero_text_col, hero_feature_col = st.columns(
        [1.15, 0.85],
        gap="large"
    )

    with hero_text_col:
        st.markdown("""
<div class="hero-title">
Personalised Thyroid Cancer Recurrence Prediction
</div>

<div class="hero-text">
Enter patient, tumour, clinical and treatment-response information to
generate a recurrence prediction, estimated probability and
patient-specific explanation.
</div>
""", unsafe_allow_html=True)



        st.markdown(
    "<div style='height: 18px;'></div>",
    unsafe_allow_html=True
)
        button_col, empty_col = st.columns([0.48, 0.52])

        with button_col:
            if st.button(
                "Start Prediction",
                key="hero_prediction_button",
                use_container_width=True
            ):
                st.switch_page("pages/1_Predict_Recurrence.py")
        st.caption(
            "Educational decision-support prototype only — not a diagnosis "
            "or replacement for professional clinical assessment."
        )
      

    with hero_feature_col:
        st.markdown("""
<div class="feature-heading">PREDICTION OUTPUT</div>
<div class="feature-title">What You Receive</div>

<div class="feature-grid">

<div class="feature-item">
<div class="feature-item-title">Recurrence prediction</div>
<div class="feature-item-text">
A predicted recurrence outcome for the entered patient profile.
</div>
</div>

<div class="feature-item">
<div class="feature-item-title">Estimated probability</div>
<div class="feature-item-text">
The model's estimated probability of recurrence for this profile.
</div>
</div>

<div class="feature-item">
<div class="feature-item-title">Personalised explanation</div>
<div class="feature-item-text">
The factors that most influenced this specific prediction.
</div>
</div>

<div class="feature-item">
<div class="feature-item-title">Downloadable summary</div>
<div class="feature-item-text">
A record of the entered information and prediction result.
</div>
</div>

</div>
""", unsafe_allow_html=True)

# =========================================================
# 6. HOW THE APPLICATION WORKS
# =========================================================
st.markdown(
    '<div class="section-heading">How RecurCheck Works</div>',
    unsafe_allow_html=True
)


step1, step2, step3 = st.columns(3, gap="large")

with step1:
    st.markdown("""
<div class="info-card">
<div class="card-number">01</div>
<div class="card-title">Enter Patient Information</div>
<div class="card-text">
Complete the patient, tumour, clinical and treatment-response fields.
</div>
</div>
""", unsafe_allow_html=True)

with step2:
    st.markdown("""
<div class="info-card">
<div class="card-number">02</div>
<div class="card-title">Generate the Prediction</div>
<div class="card-text">
The model predicts the recurrence outcome and calculates an estimated probability.
</div>
</div>
""", unsafe_allow_html=True)

with step3:
    st.markdown("""
<div class="info-card">
<div class="card-number">03</div>
<div class="card-title">Review the Result</div>
<div class="card-text">
View the prediction, patient-specific explanation and downloadable summary.
</div>
</div>
""", unsafe_allow_html=True)


# =========================================================
# 8. MODEL PERFORMANCE
# =========================================================
st.markdown(
    '<div class="section-heading">Final Model Performance</div>',
    unsafe_allow_html=True
)

st.markdown("""
<div class="section-intro">
Results from the final tuned Logistic Regression on the held-out test set.
Recall is prioritised because missed recurrence cases are the main concern.
</div>
""", unsafe_allow_html=True)

metric1, metric2, metric3 = st.columns(3, gap="large")

with metric1:
    st.markdown(f"""
<div class="metric-card">
<div class="metric-value">{MODEL_ACCURACY}</div>
<div class="metric-label">TEST ACCURACY</div>
</div>
""", unsafe_allow_html=True)

with metric2:
    st.markdown(f"""
<div class="metric-card">
<div class="metric-value">{MODEL_RECALL}</div>
<div class="metric-label">RECURRENCE RECALL</div>
</div>
""", unsafe_allow_html=True)

with metric3:
    st.markdown(f"""
<div class="metric-card">
<div class="metric-value">{MODEL_ROC_AUC}</div>
<div class="metric-label">ROC-AUC</div>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="section-intro" style="margin-top: 20px; margin-bottom: 4px;">
On the held-out test set, the model identified 39 of 43 recurrence cases
and missed 4.
</div>
""", unsafe_allow_html=True)


