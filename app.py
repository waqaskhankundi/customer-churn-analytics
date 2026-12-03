import streamlit as st

# 1. IMPORT ALL MODULAR COMPONENT INTERFACES CORRECTLY
from about import show_about_page
from batch_prediction import show_batch_page
from eda import show_eda_page
from home import show_home_page
from ml import show_ml_page  # Fixed filename mapping here
from predict_customer import show_prediction_page

# Configure the page title and wide layout (Must be at the very top)
st.set_page_config(page_title="Customer Churn Analytics", layout="wide")

# 2. SIDEBAR STRUCTURE & DESIGN OVERRIDES
with st.sidebar:
    # --------------------------------------------------
    # ULTIMATE SHADOW-DOM DESTRUCTION FOR PILL DESIGN
    # --------------------------------------------------
    st.markdown(
        """
        <style>
        /* Sidebar background structure match */
        [data-testid="stSidebar"] {
            background-color: #031525 !important; /* Deep Premium Navy Dark Blue */
            padding-top: 10px !important;
        }

        /* 1. MUKAMMAL GAIB: Kills any circle element columns or inline wrappers */
        div[data-testid="stRadio"] [role="radiogroup"] label > div:first-child,
        div[data-testid="stRadio"] [role="radiogroup"] label div[data-testid="stMarkdownContainer"]::before,
        div[data-testid="stRadio"] div[data-testid="stRadioNavItem"] label > div:first-child,
        div[role="radiogroup"] input[type="radio"] {
            display: none !important;
            visibility: hidden !important;
            width: 0px !important;
            height: 0px !important;
            margin: 0px !important;
            padding: 0px !important;
        }

        /* 2. RE-DRAFT EACH MENU OPTION TO A PREMIUM SMOOTH BLOCK CARD BUTTON */
        div[role="radiogroup"] label {
            padding: 12px 18px !important;
            margin-left: 0px !important;
            margin-bottom: 8px !important;
            border-radius: 10px !important; /* Clean rounded curves matching reference */
            background-color: transparent !important; /* Transparent state by default */
            transition: all 0.25s cubic-bezier(0.4, 0, 0.2, 1) !important;
            cursor: pointer !important;
            width: 100% !important;
            display: flex !important;
            align-items: center !important;
        }

        /* 3. HOVER LOGIC FRAMEWORK: Soft glow on pointing over options */
        div[role="radiogroup"] label:hover {
            background-color: rgba(255, 255, 255, 0.05) !important;
        }

        /* 4. REFERENCE HIGHLIGHT BLUE BOX FOR THE SINGLE CURRENT RUNNING SELECTED TAB */
        div[role="radiogroup"] label[data-checked="true"] {
            background-color: #007BFF !important; /* Vivid Electric Blue matching reference image */
            box-shadow: 0 4px 12px rgba(0, 123, 255, 0.3) !important;
        }

        /* 5. TYPOGRAPHY AND ICON COLOR SCHEMES */
        [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] h2,
        div[role="radiogroup"] label p,
        div[role="radiogroup"] label span,
        .sidebar-footer {
            color: #FFFFFF !important; /* Crisp pure high-contrast flat white color */
            font-size: 15px !important;
            font-weight: 500 !important;
            opacity: 1 !important;
        }

        /* Sticky custom developer branding configuration on lower pane */
        .sidebar-footer {
            position: fixed;
            bottom: 25px;
            left: 0px;
            right: 0px;
            text-align: center;
            font-size: 12px;
            color: #718096 !important;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )

    # --------------------------------------------------
    # BRANDING TITLE HEADER MATCHING IMAGE THEME
    # --------------------------------------------------
    st.markdown(
        """
        <div style="text-align: center; margin-bottom: 25px;">
            <h2 style="margin-bottom: 0px; font-size: 20px; font-weight: 700;">Customer Churn</h2>
            <h2 style="margin-top: 2px; font-size: 18px; font-weight: 600; color: #E2E8F0;">Analytics</h2>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Core Navigation Component Setup
    page = st.radio(
        label="",
        options=[
            "Home",
            "EDA",
            "ML Performance",
            "Predict Customer",
            "Batch Prediction",
            "About",
        ],
        format_func=lambda x: {
            "Home": "🏠  Home",
            "EDA": "📊  EDA",
            "ML Performance": "⚙️  ML Performance",
            "Predict Customer": "👤  Predict Customer",
            "Batch Prediction": "🗄️  Batch Prediction",
            "About": "ℹ️  About",
        }[x],
        label_visibility="collapsed",
    )

    # Custom Sticky Sidebar Watermark Match
    st.markdown(
        """
        <div class="sidebar-footer">
            Built with ❤️ by Waqas Khan
        </div>
        """,
        unsafe_allow_html=True,
    )

# 3. PAGE CONTENT LOGIC ROUTING (CLEAN SINGLE FUNCTIONS)
if page == "Home":
    show_home_page()

elif page == "EDA":
    show_eda_page()

elif page == "ML Performance":
    show_ml_page()

elif page == "Predict Customer":
    show_prediction_page()

elif page == "Batch Prediction":
    show_batch_page()

elif page == "About":
    show_about_page()
