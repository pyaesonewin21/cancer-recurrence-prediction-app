import base64
from pathlib import Path

import joblib
import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st
# =========================================================
# 1. PAGE SETTINGS
# =========================================================

# The main khin project folder
PROJECT_DIR = Path(__file__).resolve().parent.parent

# Full path to the logo
LOGO_PATH = PROJECT_DIR / "assets" / "recurcheckicon.png"

# Use the logo as the page icon only when the file exists.
PAGE_ICON = str(LOGO_PATH) if LOGO_PATH.exists() else None

st.set_page_config(
    page_title="Prediction | RecurCheck",
    page_icon=PAGE_ICON,
    layout="wide",
    initial_sidebar_state="collapsed"
)

# =========================================================
# 2. PAGE STYLE
# =========================================================
st.markdown("""
<style>
    @import url(
        'https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Poppins:wght@600;700;800&display=swap'
    );

    .stApp {
        background:
            radial-gradient(circle at 92% 4%, rgba(105, 198, 209, 0.11), transparent 24%),
            #F7FBFC;
        color: #19323C;
        font-family: "Inter", sans-serif;
    }

    .block-container {
        max-width: 1260px;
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

    /* Header */
    .page-header {
        background: linear-gradient(120deg, #FFFFFF, #E6F7F9);
        border: 1px solid #D8EBEE;
        border-radius: 26px;
        padding: 38px 42px;
        margin-top: 22px;
        margin-bottom: 26px;
        box-shadow: 0 16px 38px rgba(31, 91, 104, 0.09);
    }

    .page-title {
        color: #153E49;
        font-family: "Poppins", sans-serif;
        font-size: 40px;
        font-weight: 800;
        margin-bottom: 8px;
    }

    .page-text {
        color: #647C84;
        font-size: 16px;
        line-height: 1.7;
        max-width: 870px;
    }

    /* Input panel */
    .input-panel-title {
        color: #174B58;
        font-family: "Poppins", sans-serif;
        font-size: 27px;
        font-weight: 800;
        margin-bottom: 5px;
    }

    .input-panel-text {
        color: #71868D;
        font-size: 14px;
        margin-bottom: 17px;
    }

    [data-baseweb="tab-list"] {
        gap: 7px;
        background: #EAF6F7;
        border-radius: 14px;
        padding: 6px;
    }

    [data-baseweb="tab"] {
        border-radius: 10px;
        padding: 10px 14px;
        font-size: 14px;
        font-weight: 700;
        cursor: pointer;
    }

    [data-baseweb="tab-panel"] {
        background: #FFFFFF;
        border: 1px solid #DFECEE;
        border-radius: 20px;
        padding: 24px;
        margin-top: 13px;
        box-shadow: 0 12px 30px rgba(26, 83, 95, 0.07);
    }

    [data-testid="stWidgetLabel"] p {
        color: #274F59 !important;
        font-size: 15px !important;
        font-weight: 700 !important;
    }

    div[data-baseweb="select"] > div,
[data-testid="stTextInput"] input {
    background: #F8FCFC !important;
    border: 1px solid #D8E8EB !important;
    border-radius: 12px !important;
    min-height: 51px;
}

/* Show pointer cursor on dropdown fields */
div[data-baseweb="select"],
div[data-baseweb="select"] > div,
div[data-baseweb="select"] * {
    cursor: pointer !important;
}

/* Age is typed, so a text cursor is more appropriate */
[data-testid="stTextInput"] input {
    cursor: text !important;
}

    div[data-baseweb="select"] > div:hover,
    [data-testid="stTextInput"] input:focus {
        border-color: #69C6D1 !important;
    }

    [data-testid="stProgress"] > div > div > div > div {
        background: linear-gradient(90deg, #69C6D1, #287C8C);
    }

    [data-testid="stAlert"] {
        border-radius: 14px;
    }

    /* Buttons */
    .stButton > button,
    [data-testid="stDownloadButton"] > button {
        border-radius: 12px;
        min-height: 50px;
        font-size: 15px;
        font-weight: 700;
        transition: 0.18s ease;
    }

    .stButton > button[kind="primary"],
    [data-testid="stDownloadButton"] > button {
        background: linear-gradient(135deg, #69C6D1, #287C8C);
        color: white !important;
        border: none;
        box-shadow: 0 9px 20px rgba(40, 124, 140, 0.20);
    }

    .stButton > button:hover,
    [data-testid="stDownloadButton"] > button:hover {
        transform: translateY(-1px);
    }

    .stButton > button:not([kind="primary"]) {
        background: #FFFFFF;
        color: #285B66;
        border: 1px solid #CFE1E4;
        box-shadow: none;
    }

    .stButton > button:not([kind="primary"]):hover {
        background: #EAF7F8;
        border-color: #78C9D2;
        color: #174B58;
    }

    .stButton > button:disabled {
        background: #E4ECEE !important;
        color: #91A1A6 !important;
        border: 1px solid #D8E2E4 !important;
        box-shadow: none !important;
        transform: none !important;
        cursor: not-allowed;
    }


    /* Feedback and result cards */
    .waiting-card {
        background: #FFFFFF;
        border: 1px solid #DFECEE;
        border-radius: 24px;
        min-height: 245px;
        padding: 34px 30px;
        display: flex;
        flex-direction: column;
        justify-content: center;
        text-align: center;
        box-shadow: 0 14px 34px rgba(26, 83, 95, 0.08);
    }

    .waiting-logo {
        display: block;
        width: 64px;
        height: 64px;
        object-fit: contain;
        margin: 0 auto 16px;
    }

    .waiting-title {
        color: #174B58;
        font-family: "Poppins", sans-serif;
        font-size: 24px;
        font-weight: 700;
        margin-bottom: 9px;
    }

    .waiting-text {
        color: #6C8188;
        font-size: 15px;
        line-height: 1.65;
    }

    .result-card {
        border-radius: 24px;
        padding: 31px;
        margin-bottom: 18px;
        box-shadow: 0 14px 34px rgba(26, 83, 95, 0.08);
    }

    .result-high {
        background: #FFF7F5;
        border: 1px solid #F1C2BB;
    }

    .result-low {
        background: #F1FBF5;
        border: 1px solid #B8DFC7;
    }

    .result-label {
        font-size: 12px;
        font-weight: 800;
        letter-spacing: 0.8px;
        margin-bottom: 9px;
    }

    .result-high .result-label,
    .result-high .result-title {
        color: #A73B32;
    }

    .result-low .result-label,
    .result-low .result-title {
        color: #27764E;
    }

    .result-title {
        font-family: "Poppins", sans-serif;
        font-size: 25px;
        font-weight: 800;
        line-height: 1.3;
        margin-bottom: 11px;
    }

    .result-text {
        color: #526870;
        font-size: 15px;
        line-height: 1.65;
    }

    .probability-number {
        color: #174B58;
        font-family: "Poppins", sans-serif;
        font-size: 40px;
        font-weight: 800;
        margin-top: 8px;
    }

    .interpretation-card {
        background: #FFFFFF;
        border: 1px solid #DFECEE;
        border-radius: 20px;
        padding: 25px;
        margin-top: 18px;
        box-shadow: 0 10px 26px rgba(26, 83, 95, 0.06);
    }

    .interpretation-title {
        color: #174B58;
        font-family: "Poppins", sans-serif;
        font-size: 18px;
        font-weight: 700;
        margin-bottom: 9px;
    }

    .interpretation-text {
        color: #647A82;
        font-size: 15px;
        line-height: 1.7;
    }

    .mini-note {
        background: #F2FAFB;
        border: 1px solid #DCECEF;
        border-radius: 14px;
        padding: 15px 17px;
        color: #5D747C;
        font-size: 13px;
        line-height: 1.6;
        margin-top: 12px;
    }
    .completion-message {
        background: #F2FAFB;
        border: 1px solid #DCECEF;
        border-radius: 14px;
        padding: 13px 15px;
        color: #4F6C74;
        font-size: 13px;
        line-height: 1.5;
        margin-top: 10px;
    }

    .completion-warning {
        background: #FFF8F0;
        border-color: #EECFA6;
        color: #805D2E;
    }

    .influence-note {
        border-radius: 14px;
        padding: 14px 16px;
        font-size: 13px;
        line-height: 1.6;
        margin-top: 10px;
    }



    .influence-positive {
        background: #FFF7F5;
        border: 1px solid #F1C2BB;
        color: #8F3E36;
    }

    .influence-negative {
        background: #F1FBF5;
        border: 1px solid #B8DFC7;
        color: #276A49;
    }

    .factor-disclaimer {
        background: #F7FAFA;
        border-left: 4px solid #69C6D1;
        border-radius: 10px;
        padding: 12px 14px;
        color: #657B82;
        font-size: 12px;
        line-height: 1.6;
        margin-top: 12px;
    }

    
    @media (max-width: 800px) {
        .page-header {
            padding: 30px 25px;
        }

        .page-title {
            font-size: 33px;
        }

        .block-container {
            padding-left: 1rem;
            padding-right: 1rem;
        }

        [data-baseweb="tab"] {
            font-size: 12px;
            padding: 9px 8px;
        }
    }
</style>
""", unsafe_allow_html=True)

# =========================================================
# 3. EXPECTED MODEL FEATURES
# These are the 22 features retained in the final notebook.
# =========================================================
EXPECTED_FEATURES = [
    "Age",
    "Gender",
    "Smoking",
    "Hx Smoking",
    "Focality",
    "Risk",
    "T",
    "N",
    "M",
    "Stage",
    "Thyroid Function_Clinical Hypothyroidism",
    "Thyroid Function_Subclinical Hypothyroidism",
    "Adenopathy_Extensive",
    "Adenopathy_Left",
    "Adenopathy_No",
    "Adenopathy_Right",
    "Pathology_Hurthel cell",
    "Pathology_Micropapillary",
    "Pathology_Papillary",
    "Response_Excellent",
    "Response_Indeterminate",
    "Response_Structural Incomplete"
]


FACTOR_ORDER = [
    "Age",
    "Gender",
    "Current Smoking",
    "Smoking History",
    "Focality",
    "Risk Category",
    "T Classification",
    "N Classification",
    "M Classification",
    "Cancer Stage",
    "Thyroid Function",
    "Adenopathy",
    "Pathology",
    "Treatment Response"
]

DIRECT_FACTOR_NAMES = {
    "Age": "Age",
    "Gender": "Gender",
    "Smoking": "Current Smoking",
    "Hx Smoking": "Smoking History",
    "Focality": "Focality",
    "Risk": "Risk Category",
    "T": "T Classification",
    "N": "N Classification",
    "M": "M Classification",
    "Stage": "Cancer Stage"
}

PATIENT_RESULT_FIELDS = [
    "Age",
    "Gender",
    "Current Smoking",
    "History of Smoking",
    "Focality",
    "Risk Category",
    "T Classification",
    "N Classification",
    "M Classification",
    "Cancer Stage",
    "Thyroid Function",
    "Adenopathy",
    "Pathology",
    "Treatment Response"
]

MEANINGFUL_CONTRIBUTION = 1e-8
# =========================================================
# 4. FORM DEFAULTS AND EXAMPLE PROFILES
# =========================================================
DEFAULT_VALUES = {
    "age_input": "",
    "gender": "Select an option",
    "smoking": "Select an option",
    "hx_smoking": "Select an option",
    "focality": "Select an option",
    "risk": "Select an option",
    "t_class": "Select an option",
    "n_class": "Select an option",
    "m_class": "Select an option",
    "stage": "Select an option",
    "thyroid_function": "Select an option",
    "adenopathy": "Select an option",
    "pathology": "Select an option",
    "response": "Select an option"
}

EXAMPLE_PROFILE_A = {
    "age_input": "30",
    "gender": "Female",
    "smoking": "No",
    "hx_smoking": "No",
    "focality": "Uni-Focal",
    "risk": "Low",
    "t_class": "T1a",
    "n_class": "N0",
    "m_class": "M0",
    "stage": "I",
    "thyroid_function": "Euthyroid",
    "adenopathy": "No",
    "pathology": "Micropapillary",
    "response": "Excellent"
}

EXAMPLE_PROFILE_B = {
    "age_input": "65",
    "gender": "Male",
    "smoking": "Yes",
    "hx_smoking": "Yes",
    "focality": "Multi-Focal",
    "risk": "High",
    "t_class": "T4b",
    "n_class": "N1b",
    "m_class": "M1",
    "stage": "IVB",
    "thyroid_function": "Clinical Hypothyroidism",
    "adenopathy": "Extensive",
    "pathology": "Papillary",
    "response": "Structural Incomplete"
}

for key, value in DEFAULT_VALUES.items():
    if key not in st.session_state:
        st.session_state[key] = value

# =========================================================
# 5. SMALL HELPER FUNCTIONS
# =========================================================
def clear_prediction():
    """Remove an old result when the user changes an input."""
    st.session_state.pop("prediction_result", None)


def reset_form():
    """Restore all fields to their original empty values."""
    for key, value in DEFAULT_VALUES.items():
        st.session_state[key] = value

    st.session_state.pop("prediction_result", None)


def load_example(profile):
    """Load one example profile for a quick app demonstration."""
    for key, value in profile.items():
        st.session_state[key] = value

    st.session_state.pop("prediction_result", None)

@st.cache_data
def get_logo_data_uri(image_path):
    """Return the logo as a browser-ready image source when available."""
    try:
        image_bytes = Path(image_path).read_bytes()
        encoded_image = base64.b64encode(image_bytes).decode("utf-8")
        return f"data:image/png;base64,{encoded_image}"

    except (FileNotFoundError, OSError):
        return None


def get_factor_name(feature_name):
    """Convert one encoded feature name into an understandable patient factor."""
    if feature_name in DIRECT_FACTOR_NAMES:
        return DIRECT_FACTOR_NAMES[feature_name]

    if feature_name.startswith("Thyroid Function_"):
        return "Thyroid Function"

    if feature_name.startswith("Adenopathy_"):
        return "Adenopathy"

    if feature_name.startswith("Pathology_"):
        return "Pathology"

    if feature_name.startswith("Response_"):
        return "Treatment Response"

    raise ValueError("An unexpected model feature was found.")


def calculate_grouped_contributions(
    input_df,
    model,
    model_columns,
    feature_means
):
    """Calculate patient-specific Logistic Regression contributions."""
    if list(input_df.columns) != list(model_columns):
        raise ValueError("The patient feature order does not match the model.")

    if list(feature_means.index) != list(model_columns):
        raise ValueError("The saved feature means do not match the model.")

    if len(model.coef_[0]) != len(model_columns):
        raise ValueError("The model coefficient count does not match its features.")

    patient_difference = (
        input_df.iloc[0] -
        feature_means.reindex(model_columns)
    )

    feature_contributions = (
        patient_difference *
        model.coef_[0]
    )

    grouped_contributions = pd.Series(
        0.0,
        index=FACTOR_ORDER,
        dtype=float
    )

    for feature_name, contribution in feature_contributions.items():
        factor_name = get_factor_name(feature_name)
        grouped_contributions[factor_name] += float(contribution)

    return grouped_contributions


def create_contribution_figure(grouped_contributions):
    """Create the six-bar patient-specific contribution chart."""
    strongest_factors = (
        grouped_contributions
        .reindex(
            grouped_contributions.abs()
            .sort_values(ascending=False)
            .index
        )
        .head(6)
        .sort_values()
    )

    bar_colours = [
        "#A73B32" if value > 0 else "#27764E"
        for value in strongest_factors.values
    ]

    fig, ax = plt.subplots(figsize=(7.0, 4.2))
    fig.patch.set_facecolor("white")
    ax.set_facecolor("white")

    bars = ax.barh(
        strongest_factors.index,
        strongest_factors.values,
        color=bar_colours,
        height=0.58
    )

    ax.axvline(
        0,
        color="#607A82",
        linewidth=1.1,
        linestyle="--"
    )

    largest_value = max(
        strongest_factors.abs().max(),
        0.1
    )
    ax.set_xlim(
        -largest_value * 1.28,
        largest_value * 1.28
    )

    for bar, value in zip(bars, strongest_factors.values):
        label_x = value + (
            largest_value * 0.035
            if value >= 0
            else -largest_value * 0.035
        )

        ax.text(
            label_x,
            bar.get_y() + bar.get_height() / 2,
            f"{value:+.2f}",
            va="center",
            ha="left" if value >= 0 else "right",
            fontsize=9,
            color="#405A62"
        )

    ax.set_xlabel(
        "Model contribution",
        fontsize=10,
        color="#526870"
    )
    ax.tick_params(
        axis="x",
        labelsize=8,
        colors="#647A82"
    )
    ax.tick_params(
        axis="y",
        labelsize=9,
        colors="#274F59",
        length=0
    )
    ax.grid(
        axis="x",
        alpha=0.16,
        linewidth=0.8
    )

    for spine in ax.spines.values():
        spine.set_visible(False)

    fig.tight_layout()
    return fig


# =========================================================
# 6. LOAD THE SAVED MODEL FILES
# =========================================================
@st.cache_resource
def load_core_model_files():
    """Load the files required to generate a prediction."""
    model = joblib.load(
        PROJECT_DIR / "thyroid_recurrence_model.pkl"
    )

    model_columns = list(
        joblib.load(PROJECT_DIR / "model_columns.pkl")
    )

    age_scaler = joblib.load(
        PROJECT_DIR / "age_scaler.pkl"
    )

    return model, model_columns, age_scaler

@st.cache_data
def load_feature_means_file():
    """Load the training-feature means used only for explanation."""
    return joblib.load(
        PROJECT_DIR / "feature_means.pkl"
    )


model = None
model_columns = None
age_scaler = None
feature_means = None
model_error = None
explanation_file_error = None

try:
    model, model_columns, age_scaler = load_core_model_files()

    if len(model_columns) != 22 or len(set(model_columns)) != 22:
        raise ValueError("The saved model columns must contain 22 unique names.")

    if model_columns != EXPECTED_FEATURES:
        raise ValueError("The saved feature order does not match the final model.")

    if not hasattr(model, "coef_"):
        raise ValueError("The saved model is not the expected Logistic Regression model.")

    if len(model.coef_) != 1:
        raise ValueError("The saved model has an unexpected coefficient shape.")

    if len(model.coef_[0]) != len(model_columns):
        raise ValueError("The model coefficient count does not match its features.")

    if getattr(age_scaler, "n_features_in_", 1) != 1:
        raise ValueError("The saved Age scaler has an unexpected format.")

except Exception:
    model = None
    model_columns = None
    age_scaler = None
    model_error = (
        "The prediction files could not be loaded or do not match the final "
        "22-feature model. Check that 'thyroid_recurrence_model.pkl', "
        "'model_columns.pkl', and 'age_scaler.pkl' are in the main project folder."
    )

if model_error is None:
    try:
        loaded_feature_means = load_feature_means_file()

        if isinstance(loaded_feature_means, pd.Series):
            feature_means = loaded_feature_means.copy()

        elif isinstance(loaded_feature_means, dict):
            feature_means = pd.Series(
                loaded_feature_means,
                dtype=float
            )

        else:
            raise ValueError("The feature-means file has an unexpected format.")

        if (
            len(feature_means.index) != 22
            or len(set(feature_means.index)) != 22
            or set(feature_means.index) != set(model_columns)
        ):
            raise ValueError("The feature means do not match the model columns.")

        feature_means = feature_means.reindex(model_columns)

        if feature_means.isna().any():
            raise ValueError("The feature-means file contains missing values.")

    except Exception:
        feature_means = None
        explanation_file_error = (
            "Predictions are available, but the personalised factor explanation "
            "cannot be displayed because 'feature_means.pkl' is missing or does "
            "not match the final model."
        )

# =========================================================
# 7. TOP NAVIGATION
# =========================================================
logo_data_uri = get_logo_data_uri(LOGO_PATH)

brand_logo_html = (
    f'<img class="brand-image" src="{logo_data_uri}" '
    f'alt="RecurCheck logo">'
    if logo_data_uri
    else ""
)

waiting_logo_html = (
    f'<img class="waiting-logo" src="{logo_data_uri}" '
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

# =========================================================
# 8. PAGE INTRODUCTION
# =========================================================
st.markdown("""
<div class="page-header">

<div class="page-title">
Predict Recurrence Risk
</div>

<div class="page-text">
Complete the three guided sections below. The app validates the inputs,
applies the same preprocessing used in the notebook, and presents an
understandable recurrence probability with clear feedback.
</div>

</div>
""", unsafe_allow_html=True)

if model_error:
    st.error(model_error)
elif explanation_file_error:
    st.warning(explanation_file_error)


# =========================================================
# 9. MAIN INPUT AND RESULT COLUMNS
# =========================================================
input_col, result_col = st.columns([1.12, 0.88], gap="large")

with input_col:
    st.markdown('<div class="input-panel-title">Patient Information</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="input-panel-text">Complete all 14 fields or load an example profile for a quick demonstration.</div>',
        unsafe_allow_html=True
    )

    # Quick demonstration buttons
    with st.expander("Quick Demo Profiles"):
        st.caption(
            "These examples help demonstrate that changing the patient profile "
            "changes the model's probability. They are not real patients."
        )

        demo_col1, demo_col2 = st.columns(2)

        with demo_col1:
            st.button(
                "Load Example Profile A",
                on_click=load_example,
                args=(EXAMPLE_PROFILE_A,),
                use_container_width=True
            )

        with demo_col2:
            st.button(
                "Load Example Profile B",
                on_click=load_example,
                args=(EXAMPLE_PROFILE_B,),
                use_container_width=True
            )

    # The three tabs make a long form easier to navigate.
    patient_tab, tumour_tab, clinical_tab = st.tabs(
        ["Patient Details", "Tumour Information", "Clinical Findings"]
    )

    with patient_tab:
        patient_col1, patient_col2 = st.columns(2)

        with patient_col1:
            age_input = st.text_input(
                "Age",
                placeholder="Enter age from 15 to 82",
                help="The project dataset contains patients aged 15 to 82.",
                key="age_input",
                on_change=clear_prediction
            )

            gender = st.selectbox(
                "Gender",
                ["Select an option", "Female", "Male"],
                key="gender",
                on_change=clear_prediction
            )

        with patient_col2:
            smoking = st.selectbox(
                "Current Smoking",
                ["Select an option", "No", "Yes"],
                key="smoking",
                on_change=clear_prediction
            )

            hx_smoking = st.selectbox(
                "History of Smoking",
                ["Select an option", "No", "Yes"],
                key="hx_smoking",
                on_change=clear_prediction
            )

        st.markdown("""
<div class="mini-note">
Patient Details contains the four background variables retained by the
feature-selection step.
</div>
""", unsafe_allow_html=True)

    with tumour_tab:
        tumour_col1, tumour_col2 = st.columns(2)

        with tumour_col1:
            focality = st.selectbox(
                "Focality",
                ["Select an option", "Uni-Focal", "Multi-Focal"],
                help="Whether the tumour is found in one focus or multiple foci.",
                key="focality",
                on_change=clear_prediction
            )

            t_class = st.selectbox(
                "T Classification",
                ["Select an option", "T1a", "T1b", "T2", "T3a", "T3b", "T4a", "T4b"],
                help="Classification of the primary tumour.",
                key="t_class",
                on_change=clear_prediction
            )

            m_class = st.selectbox(
                "M Classification",
                ["Select an option", "M0", "M1"],
                help="Whether distant metastasis is absent or present.",
                key="m_class",
                on_change=clear_prediction
            )

        with tumour_col2:
            risk = st.selectbox(
                "Risk Category",
                ["Select an option", "Low", "Intermediate", "High"],
                help="The recorded clinical recurrence-risk category.",
                key="risk",
                on_change=clear_prediction
            )

            n_class = st.selectbox(
                "N Classification",
                ["Select an option", "N0", "N1a", "N1b"],
                help="Classification of lymph-node involvement.",
                key="n_class",
                on_change=clear_prediction
            )

            stage = st.selectbox(
                "Cancer Stage",
                ["Select an option", "I", "II", "III", "IVA", "IVB"],
                key="stage",
                on_change=clear_prediction
            )

        st.markdown("""
<div class="mini-note">
Tumour Information captures tumour size and spread, nodal involvement,
metastasis, stage, focality, and recurrence-risk category.
</div>
""", unsafe_allow_html=True)

    with clinical_tab:
        clinical_col1, clinical_col2 = st.columns(2)

        with clinical_col1:
            thyroid_function = st.selectbox(
                "Thyroid Function",
                [
                    "Select an option",
                    "Euthyroid",
                    "Clinical Hyperthyroidism",
                    "Clinical Hypothyroidism",
                    "Subclinical Hyperthyroidism",
                    "Subclinical Hypothyroidism"
                ],
                key="thyroid_function",
                on_change=clear_prediction
            )

            pathology = st.selectbox(
                "Pathology",
                [
                    "Select an option",
                    "Follicular",
                    "Hurthel cell",
                    "Micropapillary",
                    "Papillary"
                ],
                key="pathology",
                on_change=clear_prediction
            )

        with clinical_col2:
            adenopathy = st.selectbox(
                "Adenopathy",
                ["Select an option", "No", "Right", "Extensive", "Left", "Bilateral", "Posterior"],
                help="The location or extent of lymph-node involvement.",
                key="adenopathy",
                on_change=clear_prediction
            )

            response = st.selectbox(
                "Treatment Response",
                [
                    "Select an option",
                    "Indeterminate",
                    "Excellent",
                    "Structural Incomplete",
                    "Biochemical Incomplete"
                ],
                help="The recorded response following treatment.",
                key="response",
                on_change=clear_prediction
            )

        st.markdown("""
<div class="mini-note">
Clinical Findings includes thyroid function, pathology, adenopathy, and
post-treatment response.
</div>
""", unsafe_allow_html=True)

    # -----------------------------------------------------
    # COMPLETION FEEDBACK
    # -----------------------------------------------------
    dropdown_values = [
        gender,
        smoking,
        hx_smoking,
        focality,
        risk,
        t_class,
        n_class,
        m_class,
        stage,
        thyroid_function,
        adenopathy,
        pathology,
        response
    ]

    completed_fields = sum(
        value != "Select an option"
        for value in dropdown_values
    )

    age_is_valid = False
    age_validation_message = None

    if age_input.strip():
        try:
            entered_age = int(age_input)

            if 15 <= entered_age <= 82:
                age_is_valid = True
                completed_fields += 1
            else:
                age_validation_message = (
                    "Age must be between 15 and 82."
                )

        except ValueError:
            age_validation_message = (
                "Age must be entered as a whole number."
            )

    completion_ratio = completed_fields / 14
    remaining_fields = 14 - completed_fields

    st.write("")
    st.progress(
        completion_ratio,
        text=f"Form completion: {completed_fields} of 14 fields"
    )

    if remaining_fields == 0:
        st.success("All fields are complete. The profile is ready for prediction.")

    elif age_validation_message:
        st.markdown(f"""
<div class="completion-message completion-warning">
{age_validation_message}
</div>
""", unsafe_allow_html=True)

    else:
        st.markdown(f"""
<div class="completion-message">
Complete {remaining_fields} more field{
    "s" if remaining_fields != 1 else ""
} to enable prediction.
</div>
""", unsafe_allow_html=True)

    button_col1, button_col2 = st.columns([2, 1])

    with button_col1:
        predict_clicked = st.button(
            "Predict Recurrence Risk",
            type="primary",
            use_container_width=True,
            disabled=(remaining_fields != 0 or model is None)
        )

    with button_col2:
        st.button(
            "Reset",
            on_click=reset_form,
            use_container_width=True
        )

# =========================================================
# 10. VALIDATE, ENCODE, AND PREDICT
# =========================================================
if predict_clicked:
    try:
        # Validate Age separately so the user receives a clear message.
        age_value = int(age_input)

        if age_value < 15 or age_value > 82:
            st.error("Age must be between 15 and 82, matching the dataset range.")

        else:
            gender_map = {"Female": 0, "Male": 1}
            yes_no_map = {"No": 0, "Yes": 1}
            focality_map = {"Uni-Focal": 0, "Multi-Focal": 1}
            risk_map = {"Low": 0, "Intermediate": 1, "High": 2}

            t_map = {
                "T1a": 0,
                "T1b": 1,
                "T2": 2,
                "T3a": 3,
                "T3b": 4,
                "T4a": 5,
                "T4b": 6
            }

            n_map = {"N0": 0, "N1a": 1, "N1b": 2}
            m_map = {"M0": 0, "M1": 1}
            stage_map = {"I": 0, "II": 1, "III": 2, "IVA": 3, "IVB": 4}

            # Apply the scaler fitted on the notebook's training data.
            age_df = pd.DataFrame({"Age": [age_value]})
            scaled_age = age_scaler.transform(age_df)[0][0]

            # Create the exact 22 features retained in the notebook.
            input_data = {
                "Age": scaled_age,
                "Gender": gender_map[gender],
                "Smoking": yes_no_map[smoking],
                "Hx Smoking": yes_no_map[hx_smoking],
                "Focality": focality_map[focality],
                "Risk": risk_map[risk],
                "T": t_map[t_class],
                "N": n_map[n_class],
                "M": m_map[m_class],
                "Stage": stage_map[stage],

                "Thyroid Function_Clinical Hypothyroidism":
                    1 if thyroid_function == "Clinical Hypothyroidism" else 0,

                "Thyroid Function_Subclinical Hypothyroidism":
                    1 if thyroid_function == "Subclinical Hypothyroidism" else 0,

                "Adenopathy_Extensive":
                    1 if adenopathy == "Extensive" else 0,

                "Adenopathy_Left":
                    1 if adenopathy == "Left" else 0,

                "Adenopathy_No":
                    1 if adenopathy == "No" else 0,

                "Adenopathy_Right":
                    1 if adenopathy == "Right" else 0,

                "Pathology_Hurthel cell":
                    1 if pathology == "Hurthel cell" else 0,

                "Pathology_Micropapillary":
                    1 if pathology == "Micropapillary" else 0,

                "Pathology_Papillary":
                    1 if pathology == "Papillary" else 0,

                "Response_Excellent":
                    1 if response == "Excellent" else 0,

                "Response_Indeterminate":
                    1 if response == "Indeterminate" else 0,

                "Response_Structural Incomplete":
                    1 if response == "Structural Incomplete" else 0
            }

            input_df = pd.DataFrame([input_data])

            # Arrange the columns in the exact saved order.
            input_df = input_df.reindex(
                columns=model_columns,
                fill_value=0
            )

            with st.spinner("Generating the recurrence-risk prediction..."):
                prediction = int(model.predict(input_df)[0])
                probability = float(model.predict_proba(input_df)[0][1])

            # =============================================
            # PATIENT-SPECIFIC CONTRIBUTION CALCULATION
            # This explanation does not change the prediction
            # or recurrence probability generated above.
            # =============================================
            grouped_contributions = None
            contribution_error = explanation_file_error

            if feature_means is not None:
                try:
                    grouped_contributions = calculate_grouped_contributions(
                        input_df,
                        model,
                        model_columns,
                        feature_means
                    )
                except Exception:
                    contribution_error = (
                        "The prediction was generated, but its personalised "
                        "factor explanation could not be displayed because the "
                        "saved explanation files do not match the model."
                    )

            st.session_state["prediction_result"] = {
                "prediction": prediction,
                "probability": probability,
                "factor_contributions": grouped_contributions,
                "explanation_error": contribution_error,
                "Age": age_value,
                "Gender": gender,
                "Current Smoking": smoking,
                "History of Smoking": hx_smoking,
                "Focality": focality,
                "Risk Category": risk,
                "T Classification": t_class,
                "N Classification": n_class,
                "M Classification": m_class,
                "Cancer Stage": stage,
                "Thyroid Function": thyroid_function,
                "Adenopathy": adenopathy,
                "Pathology": pathology,
                "Treatment Response": response
            }

            st.toast("Prediction generated successfully.")

    except ValueError:
        st.error("Age must be entered as a whole number, for example 41.")

    except Exception:
        st.error(
            "The prediction could not be completed. Please check the entered "
            "information and confirm that the saved model files match the app."
        )

# =========================================================
# 11. DISPLAY THE RESULT
# =========================================================
with result_col:
    st.subheader("Prediction Result")

    if "prediction_result" not in st.session_state:
        

        st.markdown(f"""
<div class="waiting-card">
{waiting_logo_html}
<div class="waiting-title">
Ready When the Patient Profile Is Complete
</div>
<div class="waiting-text">
Complete all three sections or load a demo profile to generate the
recurrence-risk result, probability and personalised explanation.
</div>
</div>
""", unsafe_allow_html=True)

    else:
        result = st.session_state["prediction_result"]
        prediction = result["prediction"]
        probability = result["probability"]

        if prediction == 1:
            card_class = "result-high"
            result_title = "Higher Chance of Recurrence"
            interpretation = (
                "This profile may support closer clinical review and follow-up "
                "planning. The result should always be considered together with "
                "professional clinical judgement."
            )
        else:
            card_class = "result-low"
            result_title = "Lower Chance of Recurrence"
            interpretation = (
                "This profile shows a lower predicted likelihood of recurrence. "
                "Routine clinical follow-up should still continue according to "
                "professional guidance."
            )

        st.markdown(f"""
<div class="result-card {card_class}">
<div class="result-label">PREDICTION RESULT</div>
<div class="result-title">{result_title}</div>
<div class="result-text">
The model estimates the recurrence probability as:
</div>
<div class="probability-number">{probability:.1%}</div>
</div>
""", unsafe_allow_html=True)

        st.progress(
            probability,
            text=f"Recurrence probability: {probability:.1%}"
        )

        st.markdown(f"""
<div class="interpretation-card">
<div class="interpretation-title">Clinical Interpretation</div>
<div class="interpretation-text">{interpretation}</div>
</div>
""", unsafe_allow_html=True)

        # =================================================
        # PATIENT-SPECIFIC FACTOR-CONTRIBUTION GRAPH
        # =================================================
        with st.expander(
            "Factors Influencing This Prediction",
            expanded=True
        ):
            factor_contributions = result.get("factor_contributions")
            explanation_error = result.get("explanation_error")

            if factor_contributions is None:
                st.warning(
                    explanation_error
                    or (
                        "The prediction was generated, but its personalised "
                        "factor explanation could not be displayed."
                    )
                )

            else:
                st.write(
                    "Each bar shows how this patient’s entered information "
                    "influenced the model’s prediction compared with the "
                    "average training profile."
                )

                st.caption(
    "Red bars show factors that moved the prediction towards recurrence. "
    "Green bars show factors that moved the prediction away from recurrence. "
    "Values close to zero had little influence on this prediction."
)

                figure = create_contribution_figure(
                    factor_contributions
                )

                st.pyplot(
                    figure,
                    use_container_width=True
                )
                plt.close(figure)

                positive_factors = factor_contributions[
                    factor_contributions > MEANINGFUL_CONTRIBUTION
                ].sort_values(ascending=False)

                negative_factors = factor_contributions[
                    factor_contributions < -MEANINGFUL_CONTRIBUTION
                ].sort_values()

                if not positive_factors.empty:
                    strongest_positive = positive_factors.index[0]

                    st.markdown(f"""
<div class="influence-note influence-positive">
For this profile, <strong>{strongest_positive}</strong> had the strongest
model influence towards a recurrence prediction.
</div>
""", unsafe_allow_html=True)

                if not negative_factors.empty:
                    strongest_negative = negative_factors.index[0]

                    st.markdown(f"""
<div class="influence-note influence-negative">
For this profile, <strong>{strongest_negative}</strong> had the strongest
model influence away from a recurrence prediction.
</div>
""", unsafe_allow_html=True)

                st.markdown("""
<div class="factor-disclaimer">
These values explain how the model produced this specific prediction.
They show statistical influence within the model and do not prove that
a factor causes or prevents recurrence.
</div>
""", unsafe_allow_html=True)

        with st.expander("Review Entered Information"):
            review_items = {
                field_name: result[field_name]
                for field_name in PATIENT_RESULT_FIELDS
            }

            review_df = pd.DataFrame({
                "Patient field": list(review_items.keys()),
                "Selected value": [
        str(value)
        for value in review_items.values()
    ]
            })

            st.dataframe(
                review_df,
                use_container_width=True,
                hide_index=True
            )

        with st.expander("How the Prediction Is Created"):
            st.write(
                "The app collects 14 original variables and applies the same "
                "binary, ordinal, one-hot, and Age-scaling steps used in the "
                "notebook. The processed values are arranged into the 22 "
                "retained features expected by the final recurrence-risk "
                "model."
            )

        # Create a simple downloadable result summary.
        download_rows = {
            "Item": [
                "Prediction",
                "Recurrence Probability"
            ] + list(review_items.keys()),
            "Value": [
                result_title,
                f"{probability:.1%}"
            ] + [str(value) for value in review_items.values()]
        }

        download_df = pd.DataFrame(download_rows)

        st.download_button(
            "Download Result Summary",
            data=download_df.to_csv(index=False),
            file_name="recurcheck_prediction_summary.csv",
            mime="text/csv",
            use_container_width=True
        )

# =========================================================
# 12. MODEL INFORMATION AND DISCLAIMER
# =========================================================
with st.expander("Model Information and Limitations"):
    st.write(
        "Final model: tuned Logistic Regression using 22 retained encoded "
        "features. Recall was prioritised because missed recurrence cases are "
        "the main concern."
    )

    st.write(
        "The model was developed from 364 unique records from one public "
        "dataset and has not been externally validated. Treatment Response "
        "is assessed only after treatment has taken place. For this reason, "
        "RecurCheck is designed to support follow-up assessment and should "
        "not be used to predict recurrence at the time of initial diagnosis."
    )

