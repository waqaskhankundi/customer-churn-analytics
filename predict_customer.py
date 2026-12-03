import plotly.graph_objects as go
import streamlit as st


def show_prediction_page():
    st.title("👤 4. Single Customer Churn Prediction")
    st.markdown(
        "Manually feed internal demographics, subscription status, and accounting parameters to calculate an instant risk index score."
    )
    st.markdown("---")

    # Wrap inputs into a form to prevent live rendering calculation lagging
    with st.form("customer_input_form"):
        st.subheader("📋 Enter Customer Profile Parameters")

        # Layout divided into thematic columns
        col1, col2, col3 = st.columns(3)

        with col1:
            st.markdown("##### 👥 Demographics")
            gender = str(st.selectbox("Gender:", ["Male", "Female"]))
            senior_citizen = str(st.selectbox("Senior Citizen Status:", ["No", "Yes"]))
            partner = str(st.selectbox("Has Partner:", ["No", "Yes"]))
            dependents = str(st.selectbox("Has Dependents:", ["No", "Yes"]))

        with col2:
            st.markdown("##### ⚙️ Services Subscribed")
            # Default set to 4 months based on your example input
            tenure = int(st.slider("Tenure Length (Months):", 0, 72, 4))

            # Default set to Fiber Optic based on your example input
            internet_service = str(
                st.selectbox(
                    "Internet Service Type:",
                    ["Fiber Optic", "DSL", "No"],
                    index=0,
                )
            )
            online_security = str(
                st.selectbox(
                    "Online Security Feature:", ["No", "Yes", "No Internet"]
                )
            )

            # Default set to No based on your example input
            tech_support = str(
                st.selectbox(
                    "Tech Support Feature:",
                    ["No", "Yes", "No Internet"],
                    index=0,
                )
            )

        with col3:
            st.markdown("##### 💰 Billing & Contract")
            # Default set to Month-to-month based on your example input
            contract = str(
                st.selectbox(
                    "Contract Terms:",
                    ["Month-to-month", "One year", "Two year"],
                    index=0,
                )
            )
            payment_method = str(
                st.selectbox(
                    "Billing Engine:",
                    [
                        "Electronic check",
                        "Mailed check",
                        "Bank transfer (automatic)",
                        "Credit card (automatic)",
                    ],
                )
            )
            # Default set to $95.0 based on your example input
            monthly_charges = float(
                st.number_input(
                    "Monthly Charges ($):", 4.0, 150.0, 95.0, step=0.5
                )
            )
            total_charges = float(
                st.number_input(
                    "Total Charges ($):", 0.0, 9000.0, 380.0, step=10.0
                )
            )

        st.markdown("")
        submit_button = st.form_submit_button(
            label="🎯 Run Predictive Risk Analysis", use_container_width=True
        )

    # --------------------------------------------------
    # EVALUATION CALCULATION TRIGGER (AFTER FORM SUBMIT)
    # --------------------------------------------------
    if submit_button:
        st.markdown("---")
        st.subheader("📊 Analytical Risk Assessment Report")

        # Dynamic Rule-Based Inference Modeling Framework
        risk_score = 15.0  # Base line probability risk bias

        # Contract Penalties
        if contract == "Month-to-month":
            risk_score += 35.0
        elif contract == "Two year":
            risk_score -= 15.0

        # Tech / Fiber Service Multipliers
        if internet_service == "Fiber Optic":
            risk_score += 20.0
        if online_security == "No":
            risk_score += 10.0
        if tech_support == "No":
            risk_score += 10.0

        # Tenure Inverse Correlations
        if tenure < 6:
            risk_score += 15.0
        elif tenure > 36:
            risk_score -= 20.0

        # Billing Multiplier Risk
        if payment_method == "Electronic check" or monthly_charges > 85.0:
            risk_score += 10.0

        # Bind results between logical boundary constraints [0.0 - 100.0%]
        final_risk = float(max(min(risk_score, 99.0), 1.0))

        # Render layout presentation splitting Gauge VS Text Summarization
        res_col1, res_col2 = st.columns([1, 1.5])

        with res_col1:
            # Gauge Visualization Architecture (FIXED SYNTAX & PLACEMENT)
            fig_gauge = go.Figure(
                go.Indicator(
                    mode="gauge+number",
                    value=final_risk,
                    number={"suffix": "%", "font": {"size": 40}},
                    title={"text": "Churn Risk Index", "font": {"size": 20}},
                    gauge={
                        "axis": {"range": [0, 100], "tickwidth": 1},
                        "bar": {"color": "#1E293B"},
                        "steps": [
                            {"range": [0, 35], "color": "#10B981"},  # Low Green
                            {
                                "range": [35, 70],
                                "color": "#F59E0B",
                            },  # Medium Orange
                            {"range": [70, 100], "color": "#EF4444"},  # High Red
                        ],
                    },
                )
            )
            fig_gauge.update_layout(
                height=280, margin=dict(t=30, b=10, l=10, r=10)
            )
            st.plotly_chart(fig_gauge, use_container_width=True)

        with res_col2:
            st.markdown("##### 🛡️ Diagnostics Decision Breakdown")

            if final_risk >= 70.0:
                st.error(
                    "🚨 CRITICAL ACCOUNT ALERT: Extremely High Churn Tendency"
                )
                st.markdown(
                    f"**Assessment:** This account reflects high-risk behaviors matching historical churn clusters. Key drivers include **{contract}** structural parameters along with high monthly billing rates (${monthly_charges})."
                )
                st.markdown(
                    "👉 **Retention Recommendation:** Proactively dispatch a custom pricing plan concession incentive or priority loyalty desk call back."
                )

            elif 35.0 <= final_risk < 70.0:
                st.warning("⚠️ WARNING PROFILE: Moderate Risk Index Identified")
                st.markdown(
                    f"**Assessment:** The customer is moderately stable but shows sensitivity markers due to a tenure of **{tenure} months** mixed with modern connectivity dependencies."
                )
                st.markdown(
                    "👉 **Retention Recommendation:** Suggest cross-selling an automated clearing method subscription setup (Credit Card Auto-pay) to baseline continuous lifecycle security."
                )

            else:
                st.success(
                    "✅ HEALTHY ACCOUNT STATUS: Low Risk Retained Account"
                )
                st.markdown(
                    f"**Assessment:** Outstanding retention blueprint. Long-range setup matching highly optimized customer lifecycles with robust support variables."
                )
                st.markdown(
                    "👉 **Retention Recommendation:** No manual recovery intervention needed. Profile qualifies for standard automated premium feature upgrade lists."
                )
