import streamlit as st


def show_about_page():
    st.title("ℹ️ About Project & Developer")
    st.markdown(
        "Detailed comprehensive technical documentation, core architectural blueprints, stack configurations, and creator credentials."
    )
    st.markdown("---")

    col_a1, col_a2 = st.columns([1.8, 1.2])

    # LEFT COLUMN: THE PROJECT OVERVIEW & DOCUMENTATION
    with col_a1:
        st.subheader("📊 Customer Churn Analytics Dashboard")
        st.markdown(
            """
        This enterprise-grade application addresses a core telecom business optimization issue: **Involuntary and voluntary customer churn modeling**. By translating raw customer transaction parameters, subscription options, and lifecycles into active visual interfaces, management teams can seamlessly dispatch retention mechanisms before clients separate from corporate databases.
        
        ##### 🚀 Functional Flow Architecture:
        * **Interactive Business Overview (Home Page):** Live calculation tracking engines filtering primary KPI card counts, revenue streams, and descriptive count charts.
        * **Exploratory Data Analysis (EDA):** Full interactive multi-dimensional analytical exploration using **Plotly Express** allowing multi-select filter tracking.
        * **ML Performance Analytics:** Concrete transparent evaluation benchmarking revealing precision, recall, confusion matrix grids, and tree-based importance weights.
        * **Single Profile Risk Simulator:** Real-time user input form calculating individual conditional risk index percentages instantly.
        * **Bulk Batch Pipeline Engine:** Scalable system accepting large .CSV files, executing inline loops, and spitting back priority escalation sheets.
        """
        )

        st.markdown("")
        st.subheader("🛠️ Technology Stack Configurations")

        # Compact technical specification tables
        tech_data = {
            "Layer / Scope": [
                "User Interface (UI)",
                "Data Engineering",
                "Advanced Graphics",
                "Statistical Models",
            ],
            "Core Packages Used": [
                "Streamlit Web Framework",
                "Pandas & NumPy Systems",
                "Plotly & Seaborn Libraries",
                "Scikit-Learn Evaluation Tools",
            ],
            "Calculations": [
                "Reactive Forms / CSS Overrides",
                "Dynamic Row Preprocessing Matrices",
                "Vector Chart Overlays",
                "Inference Engine Probabilities",
            ],
        }
        st.table(tech_data)

    # RIGHT COLUMN: DEVELOPER PROFILE (ABOUT ME)
    with col_a2:
        st.subheader("👤 About the Developer")

        # Profile card simulation
        st.markdown(
            """
        <style>
        .dev-card {
            background-color: #FFFFFF;
            padding: 24px;
            border-radius: 12px;
            border: 1px solid #E2E8F0;
            box-shadow: 0 1px 3px rgba(0,0,0,0.05);
            margin-bottom: 15px;
        }
        .dev-name {
            font-size: 22px;
            font-weight: bold;
            color: #0F172A;
            margin-bottom: 5px;
        }
        .dev-title {
            font-size: 14px;
            color: #2563EB;
            font-weight: 600;
            margin-bottom: 15px;
        }
        </style>
        
        <div class="dev-card">
            <div class="dev-name">Waqas Khan</div>
            <div class="dev-title">Data Scientist & AI Engineer</div>
            <p style="color: #4B5563; font-size: 14px; line-height: 1.6;">
                Passionate about turning raw, messy business transactional datasets into beautifully structured, actionable interactive web dashboard applications. Specializing in Python ecosystem integrations, machine learning analytics, and predictive data engineering structures.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

        # Actionable professional networking channels
        st.info("🌐 **Connect & Collaborate:**")
        st.markdown("- **GitHub Portfolio:** [https://github.com/waqaskhankundi)")
        st.markdown("- **LinkedIn Connect:** [://linkedin.com](https://linkedin.com)")
        st.markdown("- **Contact Email:** `muhammadwaqaskhankundi@gmail.com`` ")

    st.markdown("---")
    st.caption("Customer Churn Analytics Ecosystem © 2026 | Built for Scale.")
