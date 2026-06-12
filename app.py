import streamlit as st
import plotly.express as px
from ai_agent import StartupAnalyzer

# --------------------------------------------------
# Page Config
# --------------------------------------------------

st.set_page_config(
    page_title="AI Startup Analyzer",
    page_icon="🚀",
    layout="wide"
)

# --------------------------------------------------
# Header
# --------------------------------------------------

st.title("🚀 AI Startup Analyzer")

st.markdown("""
Analyze startup datasets using:

✅ Pandas

✅ CrewAI

✅ Gemini

✅ Interactive Charts

✅ Business Insights
""")

# --------------------------------------------------
# Initialize Analyzer
# --------------------------------------------------

analyzer = StartupAnalyzer()

# --------------------------------------------------
# File Upload
# --------------------------------------------------

uploaded_file = st.file_uploader(
    "Upload Dataset",
    type=["csv", "xlsx", "xls", "json"]
)

# --------------------------------------------------
# Process File
# --------------------------------------------------

if uploaded_file:

    try:

        df = analyzer.load_file(uploaded_file)

        # ------------------------------------------
        # Dataset Preview
        # ------------------------------------------

        st.subheader("📋 Dataset Preview")

        st.dataframe(
            df,
            use_container_width=True
        )

        # ------------------------------------------
        # Dashboard Metrics
        # ------------------------------------------

        dashboard = analyzer.create_dashboard_data(df)

        st.subheader("📊 Dataset Metrics")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "Rows",
                dashboard["total_rows"]
            )

        with col2:
            st.metric(
                "Columns",
                dashboard["total_columns"]
            )

        with col3:
            st.metric(
                "Missing Values",
                dashboard["missing_values"]
            )

        # ------------------------------------------
        # Column Information
        # ------------------------------------------

        st.subheader("📌 Columns")

        st.write(df.columns.tolist())

        # ------------------------------------------
        # Chart Section
        # ------------------------------------------

        numeric_cols = analyzer.get_numeric_columns(df)

        categorical_cols = df.select_dtypes(
            include="object"
        ).columns.tolist()

        if numeric_cols:

            st.subheader("📈 Bar Chart")

            selected_numeric = st.selectbox(
                "Select Numeric Column",
                numeric_cols
            )

            bar_fig = px.bar(
                df,
                y=selected_numeric,
                title=f"{selected_numeric} Distribution"
            )

            st.plotly_chart(
                bar_fig,
                use_container_width=True
            )

            st.subheader("📉 Line Chart")

            line_fig = px.line(
                df,
                y=selected_numeric,
                title=f"{selected_numeric} Trend"
            )

            st.plotly_chart(
                line_fig,
                use_container_width=True
            )

        if categorical_cols and numeric_cols:

            st.subheader("🥧 Pie Chart")

            selected_category = st.selectbox(
                "Select Category Column",
                categorical_cols
            )

            selected_value = st.selectbox(
                "Select Value Column",
                numeric_cols,
                key="pie_value"
            )

            pie_fig = px.pie(
                df,
                names=selected_category,
                values=selected_value,
                title=f"{selected_value} Distribution"
            )

            st.plotly_chart(
                pie_fig,
                use_container_width=True
            )

        # ------------------------------------------
        # AI Analysis
        # ------------------------------------------

        st.subheader("🤖 AI Analysis")

        if st.button(
            "🚀 Generate AI Report",
            use_container_width=True
        ):

            with st.spinner(
                "Analyzing Dataset..."
            ):

                result = analyzer.run_analysis(
                    uploaded_file
                )

            st.success(
                "Analysis Completed!"
            )

            st.markdown("---")

            st.subheader(
                "📑 Business Analysis Report"
            )

            st.markdown(
                str(result["report"])
            )

            # --------------------------------------
            # Technical Summary
            # --------------------------------------

            with st.expander(
                "📊 Technical Summary"
            ):

                st.json(
                    result["analysis"]
                )

    except Exception as e:

        st.error(
            f"Error: {str(e)}"
        )

else:

    st.info(
        "Upload a dataset to begin analysis."
    )