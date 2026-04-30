"""
Business Analyst Copilot - Main Streamlit Application
Upload Excel/CSV files and get AI-powered insights, trends, dashboards, and recommendations.
"""

import streamlit as st
import sys
import os
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent / 'src'))

from data_processor import DataProcessor
from llm_handler import LLMHandler
from visualizer import Visualizer
import pandas as pd


# Page configuration
st.set_page_config(
    page_title="Business Analyst Copilot",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom styling
st.markdown("""
<style>
    .main {
        padding: 0rem 0rem;
    }
    .metric-box {
        background-color: #f0f2f6;
        padding: 20px;
        border-radius: 8px;
        margin: 10px 0;
    }
    .insight-box {
        background-color: #e8f4f8;
        padding: 15px;
        border-left: 4px solid #0066cc;
        border-radius: 4px;
        margin: 10px 0;
    }
</style>
""", unsafe_allow_html=True)


def initialize_session_state():
    """Initialize session state variables."""
    if 'data_processor' not in st.session_state:
        st.session_state.data_processor = DataProcessor()
    if 'llm_handler' not in st.session_state:
        try:
            st.session_state.llm_handler = LLMHandler()
        except Exception as e:
            st.session_state.llm_error = str(e)
            st.session_state.llm_handler = None
    if 'file_uploaded' not in st.session_state:
        st.session_state.file_uploaded = False


def display_header():
    """Display the application header."""
    col1, col2 = st.columns([1, 4])
    with col1:
        st.markdown("# 📊")
    with col2:
        st.markdown("## Business Analyst Copilot")
        st.markdown("*AI-Powered Data Analysis & Insights*")


def display_sidebar():
    """Display and handle sidebar controls."""
    st.sidebar.markdown("## 📁 Data Upload")
    
    uploaded_file = st.sidebar.file_uploader(
        "Upload Excel or CSV file",
        type=None,  # Accept any file type
        help="Supported formats: CSV, XLSX, XLS"
    )
    
    if uploaded_file is not None:
        try:
            if st.session_state.data_processor.load_file(uploaded_file):
                st.session_state.file_uploaded = True
                st.sidebar.success(f"✅ File loaded successfully! ({uploaded_file.name})")
            else:
                st.sidebar.error(f"❌ Unsupported file format: {uploaded_file.name}\n\nTry CSV or XLSX files")
                st.session_state.file_uploaded = False
        except Exception as e:
            st.sidebar.error(f"❌ Error loading file:\n{str(e)}")
            st.session_state.file_uploaded = False
    
    st.sidebar.markdown("---")
    st.sidebar.markdown("## ⚙️ Settings")
    
    analysis_mode = st.sidebar.radio(
        "Select Analysis Type",
        ["Dashboard", "Insights & Trends", "Visualizations", "Q&A", "Full Report"]
    )
    
    return analysis_mode, uploaded_file


def display_data_overview():
    """Display basic data overview."""
    processor = st.session_state.data_processor
    
    if processor.df is None:
        st.info("📤 Please upload a file to get started")
        return
    
    st.markdown("## 📋 Data Overview")
    
    col1, col2, col3, col4 = st.columns(4)
    
    stats = processor.get_basic_stats()
    with col1:
        st.metric("Rows", f"{stats.get('rows', 0):,}")
    with col2:
        st.metric("Columns", stats.get('columns', 0))
    with col3:
        st.metric("Missing Values", stats.get('duplicates', 0))
    with col4:
        st.metric("Memory (MB)", f"{stats.get('memory_usage', 0):.2f}")
    
    # Display column info
    with st.expander("📊 Column Details", expanded=True):
        col_info = processor.get_column_info()
        col_df = pd.DataFrame(col_info).T
        st.dataframe(col_df, use_container_width=True)
    
    # Display first few rows
    with st.expander("👀 Preview Data"):
        st.dataframe(processor.df.head(10), use_container_width=True)
    
    # Top insights
    with st.expander("💡 Initial Insights"):
        insights = processor.get_top_insights()
        for insight in insights:
            st.markdown(f"- {insight}")


def display_dashboard():
    """Display dashboard summary."""
    processor = st.session_state.data_processor
    llm_handler = st.session_state.llm_handler
    
    if processor.df is None:
        st.warning("Please upload a file first")
        return
    
    st.markdown("## 📈 Dashboard Summary")
    
    if llm_handler:
        with st.spinner("🔍 Generating dashboard summary..."):
            try:
                summary = llm_handler.generate_dashboard_summary(processor.df)
                st.markdown(summary)
            except Exception as e:
                st.error(f"Error generating summary: {str(e)}")
    else:
        st.error("LLM not available. Please configure API keys.")
        st.markdown(processor.df.describe().to_markdown())


def display_insights_and_trends():
    """Display insights and trend analysis."""
    processor = st.session_state.data_processor
    llm_handler = st.session_state.llm_handler
    
    if processor.df is None:
        st.warning("Please upload a file first")
        return
    
    st.markdown("## 🔍 Insights & Trends Analysis")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📊 AI-Generated Insights")
        if llm_handler:
            with st.spinner("Analyzing data..."):
                try:
                    col_info = processor.get_column_info()
                    insights = llm_handler.generate_insights(processor.df, col_info)
                    st.markdown(insights)
                except Exception as e:
                    st.error(f"Error: {str(e)}")
        else:
            st.error("LLM not configured")
    
    with col2:
        st.subheader("💼 Recommendations")
        if llm_handler:
            with st.spinner("Generating recommendations..."):
                try:
                    col_info = processor.get_column_info()
                    recommendations = llm_handler.generate_recommendations(processor.df, col_info)
                    st.markdown(recommendations)
                except Exception as e:
                    st.error(f"Error: {str(e)}")
        else:
            st.error("LLM not configured")


def display_visualizations():
    """Display data visualizations."""
    processor = st.session_state.data_processor
    
    if processor.df is None:
        st.warning("Please upload a file first")
        return
    
    st.markdown("## 📊 Data Visualizations")
    
    viz_type = st.selectbox(
        "Select visualization type",
        [
            "Distribution Analysis",
            "Correlation Heatmap",
            "Boxplot Comparison",
            "Scatter Plot",
            "Missing Data Analysis"
        ]
    )
    
    if viz_type == "Distribution Analysis":
        numeric_cols = processor.get_numeric_columns()
        if numeric_cols:
            column = st.selectbox("Select column", numeric_cols)
            fig, ax = Visualizer.create_distribution_plot(processor.df, column)
            st.pyplot(fig)
        else:
            st.info("No numeric columns available")
    
    elif viz_type == "Correlation Heatmap":
        fig, ax = Visualizer.create_correlation_heatmap(processor.df)
        st.pyplot(fig)
    
    elif viz_type == "Boxplot Comparison":
        numeric_cols = processor.get_numeric_columns()
        if numeric_cols:
            selected_cols = st.multiselect("Select columns", numeric_cols, default=numeric_cols[:5])
            if selected_cols:
                fig, ax = Visualizer.create_boxplot(processor.df, selected_cols)
                st.pyplot(fig)
        else:
            st.info("No numeric columns available")
    
    elif viz_type == "Scatter Plot":
        numeric_cols = processor.get_numeric_columns()
        if len(numeric_cols) >= 2:
            col1, col2 = st.columns(2)
            with col1:
                x_col = st.selectbox("X-axis", numeric_cols)
            with col2:
                y_col = st.selectbox("Y-axis", numeric_cols, index=1)
            
            if x_col and y_col:
                fig, ax = Visualizer.create_scatter_plot(processor.df, x_col, y_col)
                st.pyplot(fig)
        else:
            st.info("Need at least 2 numeric columns")
    
    elif viz_type == "Missing Data Analysis":
        fig, ax = Visualizer.create_missing_data_plot(processor.df)
        st.pyplot(fig)


def display_qa_interface():
    """Display Q&A interface for asking questions about data."""
    processor = st.session_state.data_processor
    llm_handler = st.session_state.llm_handler
    
    if processor.df is None:
        st.warning("Please upload a file first")
        return
    
    st.markdown("## 💬 Ask Questions About Your Data")
    st.markdown("*Ask any question about your dataset and get AI-powered answers*")
    
    # Example questions
    with st.expander("📌 Example Questions"):
        st.markdown("""
        - What are the top trends in the data?
        - Which metrics have the strongest correlation?
        - What are the outliers in this dataset?
        - How has the data evolved over time?
        - What are the key performance indicators?
        """)
    
    # Question input
    question = st.text_area(
        "Enter your question:",
        placeholder="e.g., What are the main patterns in the data?",
        height=100
    )
    
    col1, col2 = st.columns([4, 1])
    
    with col2:
        ask_button = st.button("🔍 Ask", use_container_width=True)
    
    if ask_button and question:
        if llm_handler:
            with st.spinner("Analyzing your question..."):
                try:
                    col_info = processor.get_column_info()
                    answer = llm_handler.answer_question(question, processor.df, col_info)
                    
                    st.markdown("### Answer:")
                    st.markdown(answer)
                    
                    # Add follow-up option
                    st.markdown("---")
                    col1, col2 = st.columns(2)
                    with col1:
                        if st.button("📌 Save Answer"):
                            st.success("Answer saved to session!")
                    with col2:
                        if st.button("📊 Show Relevant Data"):
                            # Display relevant columns
                            keywords = question.lower().split()
                            relevant_cols = []
                            for col in processor.df.columns:
                                if any(kw in col.lower() for kw in keywords):
                                    relevant_cols.append(col)
                            
                            if relevant_cols:
                                st.dataframe(processor.df[relevant_cols].head(20))
                            else:
                                st.dataframe(processor.df.head(20))
                
                except Exception as e:
                    st.error(f"Error answering question: {str(e)}")
        else:
            st.error("LLM not configured. Please set up API keys.")
    elif ask_button:
        st.warning("Please enter a question")


def display_full_report():
    """Display comprehensive report."""
    processor = st.session_state.data_processor
    llm_handler = st.session_state.llm_handler
    
    if processor.df is None:
        st.warning("Please upload a file first")
        return
    
    st.markdown("## 📑 Full Analysis Report")
    
    # Data Overview
    st.subheader("1️⃣ Data Overview")
    stats = processor.get_basic_stats()
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Rows", f"{stats.get('rows', 0):,}")
    with col2:
        st.metric("Columns", stats.get('columns', 0))
    with col3:
        st.metric("Missing Values", stats.get('duplicates', 0))
    with col4:
        st.metric("Memory (MB)", f"{stats.get('memory_usage', 0):.2f}")
    
    # Insights
    if llm_handler:
        st.subheader("2️⃣ Key Insights")
        with st.spinner("Generating insights..."):
            try:
                col_info = processor.get_column_info()
                insights = llm_handler.generate_insights(processor.df, col_info)
                st.markdown(insights)
            except Exception as e:
                st.error(f"Error: {str(e)}")
        
        # Recommendations
        st.subheader("3️⃣ Recommendations")
        with st.spinner("Generating recommendations..."):
            try:
                col_info = processor.get_column_info()
                recommendations = llm_handler.generate_recommendations(processor.df, col_info)
                st.markdown(recommendations)
            except Exception as e:
                st.error(f"Error: {str(e)}")
    
    # Visualizations
    st.subheader("4️⃣ Key Visualizations")
    
    viz_col1, viz_col2 = st.columns(2)
    
    with viz_col1:
        st.markdown("**Correlation Heatmap**")
        fig, ax = Visualizer.create_correlation_heatmap(processor.df)
        st.pyplot(fig)
    
    with viz_col2:
        st.markdown("**Missing Data**")
        fig, ax = Visualizer.create_missing_data_plot(processor.df)
        st.pyplot(fig)
    
    # Statistical Summary
    st.subheader("5️⃣ Statistical Summary")
    st.dataframe(processor.df.describe(), use_container_width=True)


def main():
    """Main application function."""
    initialize_session_state()
    
    display_header()
    
    # Sidebar
    analysis_mode, uploaded_file = display_sidebar()
    
    # Check for LLM configuration
    if 'llm_error' in st.session_state:
        st.warning(f"⚠️ LLM Configuration: {st.session_state.llm_error}")
        st.markdown("Please set up your API keys in `.env` file (see README)")
    
    st.markdown("---")
    
    # Main content based on mode
    if not st.session_state.file_uploaded:
        st.info("👈 Use the sidebar to upload a file to get started!")
        st.markdown("""
        ## 🎯 Features:
        - **📊 Dashboard** - Executive summary of your data
        - **🔍 Insights & Trends** - AI-powered analysis and recommendations
        - **📈 Visualizations** - Interactive charts and graphs
        - **💬 Q&A** - Ask questions about your data
        - **📑 Full Report** - Comprehensive analysis report
        """)
    else:
        # Display data overview always
        display_data_overview()
        st.markdown("---")
        
        # Display based on selected mode
        if analysis_mode == "Dashboard":
            display_dashboard()
        elif analysis_mode == "Insights & Trends":
            display_insights_and_trends()
        elif analysis_mode == "Visualizations":
            display_visualizations()
        elif analysis_mode == "Q&A":
            display_qa_interface()
        elif analysis_mode == "Full Report":
            display_full_report()


if __name__ == "__main__":
    main()
