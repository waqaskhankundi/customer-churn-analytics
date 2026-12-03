from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import streamlit as st


@st.cache_data
def load_data():
    BASE_DIR = Path(__file__).resolve().parent
    file_path = BASE_DIR / "data" / "WA_Fn-UseC_-Telco-Customer-Churn.csv"
    df = pd.read_csv(file_path)
    return df


def show_home_page():
    # --------------------------------------------------
    # CUSTOM CSS FOR HOME PAGE
    # --------------------------------------------------
      # --------------------------------------------------
    # CUSTOM CSS FOR HOME PAGE (FIXED TEXT VISIBILITY)
    # --------------------------------------------------
        # --------------------------------------------------
    # FINAL FIXED CSS FOR MAXIMUM VISIBILITY
    # --------------------------------------------------
       # --------------------------------------------------
    # FULLY OPTIMIZED HYBRID CSS (MAIN CONTENT VS SIDEBAR)
    # --------------------------------------------------
    st.markdown(
        """
    <style>
    /* 1. MAIN APP & BACKGROUND */
    .stApp {
        background-color: #F8FAFC !important;
    }

    /* 2. MAIN CONTENT AREA ONLY (Strict separation from sidebar) */
    [data-testid="stAppViewContainer"] [data-testid="stMain"] [data-testid="stMarkdownContainer"] h1,
    [data-testid="stAppViewContainer"] [data-testid="stMain"] [data-testid="stMarkdownContainer"] h2,
    [data-testid="stAppViewContainer"] [data-testid="stMain"] [data-testid="stMarkdownContainer"] h3,
    [data-testid="stAppViewContainer"] [data-testid="stMain"] [data-testid="stMarkdownContainer"] p,
    [data-testid="stAppViewContainer"] [data-testid="stMain"] [data-testid="stMarkdownContainer"] span,
    [data-testid="stAppViewContainer"] [data-testid="stMain"] [data-testid="stMarkdownContainer"] caption {
        color: #0F172A !important;  /* Crystal Clear Dark Slate */
        opacity: 1 !important;
    }

    /* 3. SIDEBAR TEXT RESTORATION (Forces light/white text inside dark sidebar) */
    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] h1,
    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] h2,
    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] h3,
    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p,
    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] span,
    [data-testid="stSidebar"] [data-testid="stWidgetLabel"] p,
    .sidebar-footer {
        color: #E2E8F0 !important;  /* Premium Light Slate for Dark Background */
        opacity: 1 !important;
    }

    /* 4. KPI CARDS STYLING */
    [data-testid="stMetric"] {
        background-color: #FFFFFF !important;
        padding: 20px;
        border-radius: 12px;
        border: 1px solid #E2E8F0;
        box-shadow: 0 1px 3px rgba(0,0,0,0.05);
    }

    /* Metric values */
    [data-testid="stMetricValue"] {
        color: #1D4ED8 !important; /* Premium Blue */
        font-weight: bold !important;
    }

    /* Metric labels */
    [data-testid="stMetricLabel"] div,
    [data-testid="stMetricLabel"] p {
        color: #334155 !important;
    }
    </style>
""",
        unsafe_allow_html=True,
    )


    # Load data
    df = load_data()

    # --------------------------------------------------
    # HOME PAGE HEADER
    # --------------------------------------------------
    st.title("📊 Customer Churn Analytics")
    st.markdown(
        "Explore customer behavior, churn patterns and business insights."
    )
    st.markdown("---")

    # --------------------------------------------------
    # KPI CALCULATIONS
    # --------------------------------------------------
    total_customers = len(df)
    churned_customers = len(df[df["Churn"] == "Yes"])
    churn_rate = (churned_customers / total_customers) * 100
    avg_monthly_charges = df["MonthlyCharges"].mean()

    # --------------------------------------------------
    # KPI CARDS
    # --------------------------------------------------
    st.subheader("📌 Business Overview")
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(label="👥 Total Customers", value=f"{total_customers:,}")

    with col2:
        st.metric(label="❌ Churned Customers", value=f"{churned_customers:,}")

    with col3:
        st.metric(label="📉 Churn Rate", value=f"{churn_rate:.1f}%")

    with col4:
        st.metric(
            label="💰 Avg Monthly Charges", value=f"${avg_monthly_charges:.2f}"
        )

    st.markdown("---")

    # --------------------------------------------------
    # CHARTS SECTION
    # --------------------------------------------------
    st.subheader("📈 Customer Churn Analysis")
    colors = sns.color_palette("muted")

    # ========== FIRST ROW ==========
    col_r1_1, col_r1_2 = st.columns(2)

    # 1. DONUT CHART
    with col_r1_1:
        st.markdown("### 🍩 Overall Churn Distribution")
        fig1, ax1 = plt.subplots(figsize=(6, 4))
        churn_data = df["Churn"].value_counts()
        ax1.pie(
            churn_data,
            labels=churn_data.index,
            autopct="%1.1f%%",
            startangle=90,
            colors=[colors[0], colors[1]],
            wedgeprops=dict(width=0.4, edgecolor="white"),
        )
        ax1.set_title("Overall Churn Distribution")
        st.pyplot(fig1, use_container_width=True)
        plt.close(fig1)

    # 2. CONTRACT CHART
    with col_r1_2:
        st.markdown("### 📊 Churn by Contract")
        fig2, ax2 = plt.subplots(figsize=(6, 4))
        sns.countplot(data=df, x="Contract", hue="Churn", palette="muted", ax=ax2)
        ax2.set_title("Churn by Contract Type")
        ax2.set_xlabel("Contract Type")
        ax2.set_ylabel("Customer Count")
        ax2.legend(title="Churn")
        plt.tight_layout()
        st.pyplot(fig2, use_container_width=True)
        plt.close(fig2)

    # ========== SECOND ROW ==========
    col_r2_1, col_r2_2 = st.columns(2)

    # 3. TENURE CHART
    with col_r2_1:
        st.markdown("### 📈 Churn by Tenure")
        fig3, ax3 = plt.subplots(figsize=(6, 4))
        sns.kdeplot(
            data=df,
            x="tenure",
            hue="Churn",
            fill=True,
            common_norm=False,
            palette="muted",
            alpha=0.5,
            ax=ax3,
        )
        ax3.set_title("Churn Density by Tenure")
        ax3.set_xlabel("Tenure (Months)")
        ax3.set_ylabel("Density")
        plt.tight_layout()
        st.pyplot(fig3, use_container_width=True)
        plt.close(fig3)

    # 4. INTERNET SERVICE CHART
    with col_r2_2:
        st.markdown("### 🌐 Churn by Internet Service")
        fig4, ax4 = plt.subplots(figsize=(6, 4))
        sns.countplot(
            data=df, x="InternetService", hue="Churn", palette="muted", ax=ax4
        )
        ax4.set_title("Churn by Internet Service")
        ax4.set_xlabel("Internet Service")
        ax4.set_ylabel("Customer Count")
        ax4.legend(title="Churn")
        plt.tight_layout()
        st.pyplot(fig4, use_container_width=True)
        plt.close(fig4)

    # --------------------------------------------------
    # FOOTER
    # --------------------------------------------------
    st.markdown("---")
    st.caption(
        "Customer Churn Analytics | Data Analysis using Python, Pandas, Matplotlib, Seaborn & Streamlit"
    )
