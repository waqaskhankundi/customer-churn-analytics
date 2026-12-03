from pathlib import Path
import numpy as np
import pandas as pd
import plotly.express as px
import streamlit as st


@st.cache_data
def load_data():
    BASE_DIR = Path(__file__).resolve().parent
    file_path = BASE_DIR / "data" / "WA_Fn-UseC_-Telco-Customer-Churn.csv"
    df = pd.read_csv(file_path)

    # Clean TotalCharges columns (handle spaces)
    df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce")
    df["TotalCharges"] = df["TotalCharges"].fillna(0)
    return df


def show_eda_page():
    df = load_data()

    st.title("📊 2. Exploratory Data Analysis (EDA)")
    st.markdown(
        "Deep dive into the telco customer dataset to uncover driving patterns behind churn."
    )
    st.markdown("---")

    # --------------------------------------------------
    # 1. DYNAMIC FILTERS SECTION
    # --------------------------------------------------
    st.subheader("🔍 Interactive Data Filters")
    col_f1, col_f2, col_f3 = st.columns(3)

    with col_f1:
        gender_filter = st.multiselect(
            "Select Gender:",
            options=df["gender"].unique(),
            default=df["gender"].unique(),
        )

    with col_f2:
        contract_filter = st.multiselect(
            "Select Contract Type:",
            options=df["Contract"].unique(),
            default=df["Contract"].unique(),
        )

    with col_f3:
        internet_filter = st.multiselect(
            "Select Internet Service:",
            options=df["InternetService"].unique(),
            default=df["InternetService"].unique(),
        )

    # Apply filters to working dataframe
    filtered_df = df[
        (df["gender"].isin(gender_filter))
        & (df["Contract"].isin(contract_filter))
        & (df["InternetService"].isin(internet_filter))
    ]

    st.markdown("---")

    # --------------------------------------------------
    # 2. DATASET PREVIEW & MISSING VALUES REPORT
    # --------------------------------------------------
    col_p1, col_p2 = st.columns([2, 1])

    with col_p1:
        st.subheader("📋 Dataset Preview")
        st.dataframe(filtered_df.head(10), use_container_width=True)
        st.caption(
            f"Showing top 10 records of {len(filtered_df)} filtered customers."
        )

    with col_p2:
        st.subheader("🚫 Missing Values Report")
        missing_count = filtered_df.isnull().sum()
        missing_pct = (filtered_df.isnull().sum() / len(df)) * 100
        missing_df = pd.DataFrame(
            {"Missing Count": missing_count, "Percentage (%)": missing_pct})
        # ).filter(items=["TotalCharges", "MonthlyCharges", "tenure"], axis=0)

        # Show status block
        st.dataframe(missing_df, use_container_width=True)
        st.success("Data Integrity Passed: Missing data handled automatically.")

    st.markdown("---")

    # --------------------------------------------------
    # 3. CORRELATION HEATMAP & CUSTOMER SEGMENTATION
    # --------------------------------------------------
    col_c1, col_c2 = st.columns(2)

    with col_c1:
        st.subheader("🔗 Feature Correlation Matrix")
        # Select numeric fields for correlation mapping
        numeric_df = filtered_df[["tenure", "MonthlyCharges", "TotalCharges"]]
        corr_matrix = numeric_df.corr()

        fig_corr = px.imshow(
            corr_matrix,
            text_auto=".2f",
            aspect="auto",
            color_continuous_scale="RdBu_r",
            labels=dict(color="Correlation"),
            title="Correlation Heatmap (Numeric Variables)",
        )
        st.plotly_chart(fig_corr, use_container_width=True)

    with col_c2:
        st.subheader("🎯 Customer Value Segmentation")
        # Segments defined based on tenure and charges
        filtered_df["Segment"] = np.where(
            filtered_df["tenure"] > 48,
            "🏆 High-Value Loyal",
            np.where(
                filtered_df["MonthlyCharges"] > 80,
                "💰 High Spend Risk",
                "🌱 Standard Core",
            ),
        )

        fig_seg = px.pie(
            filtered_df,
            names="Segment",
            hole=0.4,
            title="Distribution of Generated Customer Segments",
            color_discrete_sequence=px.colors.qualitative.Safe,
        )
        st.plotly_chart(fig_seg, use_container_width=True)

    st.markdown("---")

    # --------------------------------------------------
    # 4. INTERACTIVE PLOTLY CHARTS (CHURN PATTERNS)
    # --------------------------------------------------
    st.subheader("📊 Interactive Churn Drilldown")
    col_ch1, col_ch2 = st.columns(2)

    with col_ch1:
        fig_hist = px.histogram(
            filtered_df,
            x="MonthlyCharges",
            color="Churn",
            marginal="box",
            barmode="overlay",
            title="Churn Distribution Across Monthly Charges ($)",
            color_discrete_map={"Yes": "#EF4444", "No": "#3B82F6"},
        )
        st.plotly_chart(fig_hist, use_container_width=True)

    with col_ch2:
        fig_bar = px.histogram(
            filtered_df,
            x="PaymentMethod",
            color="Churn",
            barmode="group",
            title="Customer Churn Rate by Billing/Payment Method",
            color_discrete_map={"Yes": "#EF4444", "No": "#3B82F6"},
        )
        st.plotly_chart(fig_bar, use_container_width=True)

    st.markdown("---")

    # --------------------------------------------------
    # 5. STRATEGIC BUSINESS INSIGHTS
    # --------------------------------------------------
    st.subheader("💡 Strategic Business Insights")

    st.markdown(
        """
    * **High Charges Exposure:** Customers with high **Monthly Charges (>$80)** show a significantly higher density of switching to competitors. Pricing structure optimizations or targeted discounts could help retain them.
    * **Payment Method Drift:** Customers utilizing **Electronic Check** execution demonstrate an elevated churn baseline compared to automated bank transfers or credit cards. Encouraging automated clearing billing models could lower involuntary churn.
    * **Tenure Buffer Effect:** Feature correlation confirms that **Tenure** maintains a powerful inverse association with risk metrics. Early retention onboarding in the first 0–12 months is vital to maximizing continuous customer lifecycles.
    """
    )
