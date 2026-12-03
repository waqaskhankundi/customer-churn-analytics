import io
import pandas as pd
import streamlit as st


def show_batch_page():
    st.title("🗄️ 5. Bulk Batch Churn Prediction")
    st.markdown(
        "Upload enterprise customer CSV matrix files to compute large-scale database risks, perform automated segmentation partitioning, and extract actionable diagnostic sheets."
    )
    st.markdown("---")

    # 1. FILE UPLOAD INTERFACE
    st.subheader("📤 Step 1: Upload Enterprise CSV Dataset")
    uploaded_file = st.file_uploader(
        "Choose a CSV file containing customer records:", type=["csv"]
    )

    if uploaded_file is not None:
        try:
            # Load the file safely into memory
            raw_df = pd.read_csv(uploaded_file)
            st.success("✅ Dataset loaded successfully!")

            # 2. VALIDATION OF ESSENTIAL SCHEMAS
            required_cols = ["tenure", "MonthlyCharges", "Contract"]
            missing_schema = [
                col for col in required_cols if col not in raw_df.columns
            ]

            if missing_schema:
                st.error(
                    f"❌ Schema validation failed. Your CSV must contain these key fields: {required_cols}. Missing: {missing_schema}"
                )
                return

            st.markdown("---")
            st.subheader("⚙️ Step 2: Processing Bulk Risk Matrix Analytics")

            # 3. INTERACTIVE BATCH SCORING ALGORITHM ENGINE LOOP
            with st.spinner("Executing pipeline inference modeling vectors..."):
                processed_rows = []

                for _, row in raw_df.iterrows():
                    # Base calibration logic parameters mirroring single system setup
                    score = 15.0

                    # Evaluate Contract vectors safely handling variations
                    contract_val = str(row["Contract"]).strip().lower()
                    if "month" in contract_val:
                        score += 35.0
                    elif "two" in contract_val or "2" in contract_val:
                        score -= 15.0

                    # Evaluate Tenure vector thresholds
                    tenure_val = float(row["tenure"])
                    if tenure_val < 6:
                        score += 15.0
                    elif tenure_val > 36:
                        score -= 20.0

                    # Evaluate Financial pricing vector friction metrics
                    charge_val = float(row["MonthlyCharges"])
                    if charge_val > 85.0:
                        score += 10.0

                    # Contextual safety checks for secondary categorical dimensions if present
                    if (
                        "InternetService" in row
                        and str(row["InternetService"]).strip().lower()
                        == "fiber optic"
                    ):
                        score += 20.0
                    if "tech_support" in row and str(
                        row["tech_support"]
                    ).strip().lower() == "no":
                        score += 10.0

                    # Enforce absolute structural probability bounds [1% - 99%]
                    final_calculated_risk = max(min(score, 99.0), 1.0)
                    processed_rows.append(final_calculated_risk)

                # Append newly computed analytics columns into working matrix dataframe
                output_df = raw_df.copy()
                output_df["Churn_Risk_Score_%"] = processed_rows
                output_df["Risk_Category"] = pd.cut(
                    output_df["Churn_Risk_Score_%"],
                    bins=[0, 35, 70, 100],
                    labels=["Low Health", "Medium Watchlist", "🚨 High Risk"],
                )

            # 4. DATA PRESENTATION & METRIC CARDS OVERVIEW
            high_risk_count = len(
                output_df[output_df["Risk_Category"] == "🚨 High Risk"]
            )
            col_b1, col_b2, col_b3 = st.columns(3)
            with col_b1:
                st.metric(
                    label="📋 Total Processed Accounts", value=f"{len(output_df):,}"
                )
            with col_b2:
                st.metric(
                    label="🔥 Identified High-Risk Accounts",
                    value=high_risk_count,
                    delta=f"{(high_risk_count / len(output_df)) * 100:.1f}% Total Batch",
                    delta_color="inverse",
                )
            with col_b3:
                st.metric(
                    label="📉 Mean Batch Churn Index",
                    value=f"{output_df['Churn_Risk_Score_%'].mean():.1f}%",
                )

            # 5. DYNAMIC HIGH RISK ACCOUNT FILTER TOGGLE
            st.markdown("")
            st.subheader("🔍 Step 3: Filter & Review Computed Database Output")

            filter_toggle = st.checkbox(
                "🎯 Show ONLY Critical High-Risk Accounts (Risk Score >= 70%)"
            )
            if filter_toggle:
                display_df = output_df[
                    output_df["Churn_Risk_Score_%"] >= 70.0
                ].sort_values(by="Churn_Risk_Score_%", ascending=False)
            else:
                display_df = output_df.sort_values(
                    by="Churn_Risk_Score_%", ascending=False
                )

            st.dataframe(display_df, use_container_width=True)

            # 6. EXPORTING/DOWNLOADING PROCESSED CSV INTERFACES
            st.markdown("---")
            st.subheader("💾 Step 4: Export Diagnostic Reports")

            # Inline utility converter function converting DataFrame safely into CSV bytes object
            @st.cache_data
            def convert_df_to_csv_bytes(df_to_convert):
                return df_to_convert.to_csv(index=False).encode("utf-8")

            entire_batch_csv = convert_df_to_csv_bytes(output_df)
            only_high_risk_csv = convert_df_to_csv_bytes(
                output_df[output_df["Churn_Risk_Score_%"] >= 70.0]
            )

            d_col1, d_col2 = st.columns(2)
            with d_col1:
                st.download_button(
                    label="📥 Download Complete Prediction Sheet (.CSV)",
                    data=entire_batch_csv,
                    file_name="complete_churn_predictions.csv",
                    mime="text/csv",
                    use_container_width=True,
                )
            with d_col2:
                st.download_button(
                    label="🚨 Download ONLY High-Risk Escalation Sheet (.CSV)",
                    data=only_high_risk_csv,
                    file_name="high_risk_priority_retention.csv",
                    mime="text/csv",
                    use_container_width=True,
                )

        except Exception as e:
            st.error(
                f"An error occurred while parsing the CSV structural components: {str(e)}"
            )

    else:
        # User notification fallback placeholder when environment is empty
        st.info(
            "💡 **Awaiting Batch Transmission:** Please upload a structured .CSV table file to calculate batch probability risk matrices."
        )
