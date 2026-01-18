"""
Grocery Mart Sales Optimization Dashboard
==========================================
Streamlit web application for visualizing and analyzing grocery mart data.
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# Set Plotly default template to clean white theme
px.defaults.template = "plotly_white"

# Helper function to apply clean white theme to charts
def apply_clean_theme(fig):
    """Apply clean white theme to Plotly figure."""
    fig.update_layout(
        plot_bgcolor='rgba(255,255,255,1)',
        paper_bgcolor='rgba(255,255,255,1)',
        font=dict(color='#333333', size=12),
        xaxis=dict(gridcolor='rgba(0,0,0,0.1)', linecolor='#e0e0e0'),
        yaxis=dict(gridcolor='rgba(0,0,0,0.1)', linecolor='#e0e0e0'),
        title_font=dict(color='#1f4e79', size=16)
    )
    return fig
import sys
from pathlib import Path

# Add parent directory to path
sys.path.append(str(Path(__file__).parent.parent))

from utils.data_loader import DataLoader
from backend.database import GroceryMartDB
from models.analytics import GroceryMartAnalytics

# Page configuration
st.set_page_config(
    page_title="Grocery Mart Sales Optimization",
    page_icon=None,
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS - Professional Clean Theme
st.markdown("""
    <style>
    /* Import Google Fonts for professional typography */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
    
    /* Hide Streamlit header and menu */
    #MainMenu {visibility: hidden;}
    header {visibility: hidden;}
    footer {visibility: hidden;}
    .stDeployButton {display: none;}
    div[data-testid="stToolbar"] {visibility: hidden; height: 0; position: fixed; top: 0;}
    div[data-testid="stDecoration"] {display: none;}
    
    /* Hide loading spinners and status indicators completely */
    .stSpinner {display: none !important; visibility: hidden !important;}
    div[data-testid="stSpinner"] {display: none !important; visibility: hidden !important;}
    .stStatusWidget {display: none !important; visibility: hidden !important;}
    [data-testid="stStatusWidget"] {display: none !important; visibility: hidden !important;}
    
    /* Hide any colored status indicators/blobs/spheres */
    .stStatus {display: none !important; visibility: hidden !important;}
    [class*="spinner"] {display: none !important; visibility: hidden !important;}
    [class*="status"] {display: none !important; visibility: hidden !important;}
    
    /* Hide Streamlit status elements */
    .stAlert {display: none !important; visibility: hidden !important;}
    [data-baseweb="spinner"] {display: none !important; visibility: hidden !important;}
    
    /* Hide all loading indicators */
    [data-testid="stAppViewContainer"] > div > div > div[class*="spinner"] {display: none !important;}
    div[class*="loading"] {display: none !important;}
    div[class*="Loading"] {display: none !important;}
    
    /* Hide any colored blob indicators */
    svg[class*="spinner"], circle[class*="spinner"] {display: none !important;}
    .element-container:has(.stSpinner) {display: none !important;}
    
    /* Main background - Clean White with subtle gradient */
    .stApp {
        background: linear-gradient(135deg, #f5f7fa 0%, #ffffff 100%);
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    }
    
    /* Main container - Minimal padding to move content up */
    .main .block-container {
        padding-top: 0.5rem;
        padding-bottom: 2rem;
        max-width: 1400px;
    }
    
    /* Header styling - Professional and impressive */
    .main-header {
        font-size: 2.8rem;
        font-weight: 700;
        background: linear-gradient(135deg, #1f4e79 0%, #2d5f8f 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        text-align: center;
        padding: 0.5rem 0;
        margin-bottom: 0.5rem;
        letter-spacing: -0.5px;
        line-height: 1.2;
    }
    
    /* Section headers - Professional styling with reduced spacing */
    h1 {
        color: #1f4e79 !important;
        font-weight: 700 !important;
        font-size: 2rem !important;
        margin-top: 0.5rem !important;
        margin-bottom: 0.75rem !important;
        padding-bottom: 0.5rem;
        border-bottom: 3px solid #1f4e79;
        letter-spacing: -0.3px;
    }
    
    h2 {
        color: #2d5f8f !important;
        font-weight: 600 !important;
        font-size: 1.5rem !important;
        margin-top: 0.75rem !important;
        margin-bottom: 0.5rem !important;
    }
    
    h3 {
        color: #3d6fa3 !important;
        font-weight: 600 !important;
        font-size: 1.25rem !important;
        margin-top: 0.5rem !important;
        margin-bottom: 0.5rem !important;
    }
    
    /* Metric cards - clean white theme */
    .metric-card {
        background-color: #f8f9fa;
        padding: 1rem;
        border-radius: 0.5rem;
        margin: 0.5rem 0;
        border: 1px solid #e0e0e0;
    }
    
    /* Streamlit metric styling - Professional cards */
    .stMetric {
        background: linear-gradient(135deg, #ffffff 0%, #f8f9fa 100%);
        padding: 1.5rem;
        border-radius: 12px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.07), 0 1px 3px rgba(0,0,0,0.06);
        border: 1px solid #e8ecef;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
        position: relative;
        overflow: hidden;
    }
    
    .stMetric::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        height: 4px;
        background: linear-gradient(90deg, #1f4e79 0%, #2d5f8f 100%);
    }
    
    .stMetric:hover {
        box-shadow: 0 10px 25px rgba(0,0,0,0.12), 0 4px 10px rgba(0,0,0,0.08);
        transform: translateY(-2px);
        border-color: #1f4e79;
    }
    
    /* Text colors */
    .stMarkdown, .stText, p {
        color: #333333 !important;
    }
    
    /* Sidebar - light theme */
    .css-1d391kg {
        background-color: #f8f9fa;
    }
    
    /* Sidebar text */
    [data-testid="stSidebar"] {
        background-color: #f8f9fa;
    }
    
    [data-testid="stSidebar"] .stMarkdown {
        color: #333333 !important;
    }
    
    /* Dataframe styling - Professional tables */
    .dataframe {
        background-color: #ffffff;
        color: #212529;
        border: 1px solid #dee2e6;
        border-radius: 8px;
        overflow: hidden;
        box-shadow: 0 2px 4px rgba(0,0,0,0.05);
    }
    
    /* Table headers - Professional styling */
    thead tr th {
        background: linear-gradient(135deg, #1f4e79 0%, #2d5f8f 100%) !important;
        color: #ffffff !important;
        font-weight: 600;
        font-size: 0.875rem;
        text-transform: uppercase;
        letter-spacing: 0.5px;
        padding: 1rem !important;
        border-bottom: 2px solid #1a3d5f !important;
    }
    
    /* Table rows - Clean and readable */
    tbody tr {
        background-color: #ffffff !important;
        color: #212529 !important;
        border-bottom: 1px solid #f0f0f0 !important;
        transition: background-color 0.2s ease;
    }
    
    tbody tr:hover {
        background-color: #f8f9fa !important;
        transform: scale(1.01);
    }
    
    tbody tr:nth-child(even) {
        background-color: #fafbfc !important;
    }
    
    tbody td {
        padding: 0.75rem 1rem !important;
        font-size: 0.9rem;
    }
    
    /* Streamlit widgets */
    .stSelectbox label, .stSlider label, .stRadio label, .stCheckbox label {
        color: #000000 !important;
        font-weight: 500;
    }
    
    /* All selectbox text - make it black */
    .stSelectbox * {
        color: #000000 !important;
    }
    
    /* Selectbox value display */
    div[data-baseweb="select"] > div {
        color: #000000 !important;
    }
    
    /* Selectbox placeholder and selected value */
    .stSelectbox [data-baseweb="select"] input,
    .stSelectbox [data-baseweb="select"] div[role="combobox"] {
        color: #000000 !important;
    }
    
    /* Expander styling */
    .streamlit-expanderHeader {
        background-color: #f8f9fa;
        color: #1f4e79;
        border: 1px solid #e0e0e0;
        border-radius: 0.5rem;
    }
    
    /* Divider */
    hr {
        border-color: #e0e0e0;
        margin: 2rem 0;
    }
    
    /* Prevent metric value truncation */
    .stMetric {
        overflow: visible !important;
    }
    
    .stMetric [data-testid="stMetricValue"] {
        font-size: 1.5rem !important;
        white-space: normal !important;
        overflow: visible !important;
        text-overflow: clip !important;
        word-break: break-word !important;
        color: #1f4e79;
        font-weight: 700;
        letter-spacing: -0.3px;
        margin-bottom: 0.25rem;
        line-height: 1.4;
        max-width: 100% !important;
        display: block !important;
        width: 100% !important;
    }
    
    /* Metric container - allow full width */
    [data-testid="stMetricContainer"] {
        overflow: visible !important;
        width: 100% !important;
        min-width: 0 !important;
    }
    
    /* Metric column - allow wrapping */
    [data-testid="column"] .stMetric {
        min-width: 0 !important;
        width: 100% !important;
    }
    
    .stMetric [data-testid="stMetricLabel"] {
        white-space: normal !important;
        overflow: visible !important;
        color: #6c757d;
        font-size: 0.875rem;
        font-weight: 500;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }
    
    /* Buttons - Professional styling */
    .stButton>button {
        background: linear-gradient(135deg, #1f4e79 0%, #2d5f8f 100%);
        color: white;
        border-radius: 8px;
        border: none;
        padding: 0.625rem 1.75rem;
        font-weight: 600;
        font-size: 0.9rem;
        box-shadow: 0 2px 4px rgba(31, 78, 121, 0.2);
        transition: all 0.3s ease;
    }
    
    .stButton>button:hover {
        background: linear-gradient(135deg, #2d5f8f 0%, #3d6fa3 100%);
        box-shadow: 0 4px 8px rgba(31, 78, 121, 0.3);
        transform: translateY(-1px);
    }
    
    /* Selectbox and other inputs - Professional */
    .stSelectbox>div>div {
        background-color: #ffffff;
        border: 2px solid #dee2e6;
        border-radius: 8px;
        transition: all 0.3s ease;
    }
    
    .stSelectbox>div>div:hover {
        border-color: #1f4e79;
        box-shadow: 0 2px 4px rgba(31, 78, 121, 0.1);
    }
    
    /* Selectbox text - make it black/visible */
    .stSelectbox [data-baseweb="select"] {
        color: #000000 !important;
    }
    
    .stSelectbox [data-baseweb="select"] > div {
        color: #000000 !important;
    }
    
    .stSelectbox div[role="listbox"] {
        color: #000000 !important;
    }
    
    /* Make selectbox selected value visible */
    .stSelectbox [data-baseweb="select"] > div > div {
        color: #000000 !important;
        font-weight: 500;
    }
    
    /* Selectbox options */
    .stSelectbox ul li {
        color: #000000 !important;
    }
    
    /* Radio buttons text */
    .stRadio label {
        color: #000000 !important;
    }
    
    /* Checkbox text */
    .stCheckbox label {
        color: #000000 !important;
    }
    
    /* Slider labels */
    .stSlider label {
        color: #000000 !important;
    }
    
    /* Info, warning, success boxes - Professional */
    .stInfo {
        background: linear-gradient(135deg, #e3f2fd 0%, #f0f7ff 100%);
        border-left: 4px solid #2196f3;
        border-radius: 8px;
        padding: 1rem;
        box-shadow: 0 2px 4px rgba(33, 150, 243, 0.1);
    }
    
    .stWarning {
        background: linear-gradient(135deg, #fff3e0 0%, #fff8f0 100%);
        border-left: 4px solid #ff9800;
        border-radius: 8px;
        padding: 1rem;
        box-shadow: 0 2px 4px rgba(255, 152, 0, 0.1);
    }
    
    .stSuccess {
        background: linear-gradient(135deg, #e8f5e9 0%, #f1f8f4 100%);
        border-left: 4px solid #4caf50;
        border-radius: 8px;
        padding: 1rem;
        box-shadow: 0 2px 4px rgba(76, 175, 80, 0.1);
    }
    
    .stError {
        background: linear-gradient(135deg, #ffebee 0%, #fff5f6 100%);
        border-left: 4px solid #f44336;
        border-radius: 8px;
        padding: 1rem;
        box-shadow: 0 2px 4px rgba(244, 67, 54, 0.1);
    }
    
    /* Sidebar - Professional styling */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #f8f9fa 0%, #ffffff 100%);
        border-right: 1px solid #e0e0e0;
    }
    
    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] {
        color: #212529;
    }
    
    /* Divider - Enhanced with reduced spacing */
    hr {
        border: none;
        height: 2px;
        background: linear-gradient(90deg, transparent 0%, #1f4e79 50%, transparent 100%);
        margin: 1rem 0;
    }
    
    /* Reduce spacing between elements */
    .element-container {
        margin-bottom: 0.75rem;
    }
    
    /* Reduce spacing in columns */
    [data-testid="column"] {
        padding: 0.25rem;
    }
    
    /* Reduce spacing in metrics */
    .stMetric {
        margin-bottom: 0.5rem;
    }
    
    /* Spinner - Professional */
    .stSpinner > div {
        border-color: #1f4e79 transparent transparent transparent;
    }
    
    /* Radio buttons - Professional */
    .stRadio > div {
        gap: 0.75rem;
    }
    
    .stRadio > div > label {
        padding: 0.5rem 1rem;
        border-radius: 6px;
        transition: all 0.2s ease;
    }
    
    .stRadio > div > label:hover {
        background-color: #f8f9fa;
    }
    
    /* Checkbox - Professional */
    .stCheckbox > label {
        font-weight: 500;
        padding: 0.25rem 0;
    }
    
    /* Slider - Professional */
    .stSlider {
        padding: 1rem 0;
    }
    
    /* Expander - Professional */
    .streamlit-expanderHeader {
        background: linear-gradient(135deg, #f8f9fa 0%, #ffffff 100%);
        color: #1f4e79;
        border: 1px solid #dee2e6;
        border-radius: 8px;
        padding: 0.75rem 1rem;
        font-weight: 600;
        transition: all 0.3s ease;
    }
    
    .streamlit-expanderHeader:hover {
        background: linear-gradient(135deg, #ffffff 0%, #f8f9fa 100%);
        border-color: #1f4e79;
        box-shadow: 0 2px 4px rgba(0,0,0,0.05);
    }
    
    /* Code blocks - Professional */
    .stCodeBlock {
        border-radius: 8px;
        border: 1px solid #dee2e6;
    }
    
    /* Overall text improvements */
    p, li {
        line-height: 1.5;
        color: #495057;
        margin-bottom: 0.5rem;
    }
    
    /* Compact spacing */
    .element-container {
        margin-bottom: 0.5rem;
    }
    
    /* Reduce spacing in streamlit components */
    .stDataFrame {
        margin-top: 0.5rem;
        margin-bottom: 0.5rem;
    }
    
    /* Reduce spacing in plotly charts */
    [data-testid="stPlotlyChart"] {
        margin-top: 0.5rem;
        margin-bottom: 0.5rem;
    }
    </style>
""", unsafe_allow_html=True)


@st.cache_resource
def initialize_system():
    """Initialize data loading and database."""
    loader = DataLoader(data_dir='data')
    if loader.load_all_data():
        loader.preprocess_data()
        db = GroceryMartDB(db_path='grocery_mart.db')
        db.load_data_from_dataframes(loader)
        analytics = GroceryMartAnalytics(db)
        return loader, db, analytics
    return None, None, None


def main():
    """Main dashboard application."""
    st.markdown('<h1 class="main-header">Grocery Mart Sales Optimization System</h1>', unsafe_allow_html=True)
    st.markdown("<div style='margin: 0.25rem 0;'></div>", unsafe_allow_html=True)
    
    # Initialize system
    loader, db, analytics = initialize_system()
    
    if loader is None or db is None or analytics is None:
        st.error("Failed to initialize system. Please check data files.")
        return
    
    # Sidebar navigation - Logical flow: Overview → Performance → Products → Customers → Advanced → Action Items
    st.sidebar.title("Navigation")
    page = st.sidebar.selectbox(
        "Select Analysis",
        [
            "Overview Dashboard",
            "Sales Ranking",
            "Revenue & Profitability",
            "Product Performance",
            "Customer Analytics",
            "Market Basket Analysis",
            "Time-Based Patterns",
            "Prescriptive Insights",
            "Recommendations"
        ]
    )
    
    if page == "Overview Dashboard":
        show_overview(loader, db, analytics)
    elif page == "Sales Ranking":
        show_sales_ranking(db, analytics)
    elif page == "Revenue & Profitability":
        show_revenue_profitability(db, analytics)
    elif page == "Product Performance":
        show_product_performance(db, analytics)
    elif page == "Customer Analytics":
        show_customer_analytics(db, analytics)
    elif page == "Market Basket Analysis":
        show_basket_analysis(analytics)
    elif page == "Time-Based Patterns":
        show_time_patterns(db, analytics)
    elif page == "Prescriptive Insights":
        show_prescriptive_insights(db, analytics)
    elif page == "Recommendations":
        show_recommendations(analytics)


def show_overview(loader, db, analytics):
    """Display overview dashboard."""
    # Key metrics - moved to top, before header
    metrics = analytics.calculate_profitability_metrics()
    summary = loader.get_data_summary()
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        revenue = metrics.get('total_revenue', 0)
        # Use HTML to ensure full number display
        revenue_formatted = f"{revenue:,.2f}"
        st.markdown(f'<div style="text-align: center;"><div style="font-size: 0.875rem; color: #6c757d; margin-bottom: 0.5rem; text-transform: uppercase; letter-spacing: 0.5px;">Total Revenue (6 months)</div><div style="font-size: 1.4rem; color: #1f4e79; font-weight: 700;">NPR {revenue_formatted}</div></div>', unsafe_allow_html=True)
    
    with col2:
        profit = metrics.get('total_profit', 0)
        profit_formatted = f"{profit:,.2f}"
        st.markdown(f'<div style="text-align: center;"><div style="font-size: 0.875rem; color: #6c757d; margin-bottom: 0.5rem; text-transform: uppercase; letter-spacing: 0.5px;">Total Profit</div><div style="font-size: 1.4rem; color: #1f4e79; font-weight: 700;">NPR {profit_formatted}</div></div>', unsafe_allow_html=True)
    
    with col3:
        margin = metrics.get('overall_margin', 0)
        st.markdown(f'<div style="text-align: center;"><div style="font-size: 0.875rem; color: #6c757d; margin-bottom: 0.5rem; text-transform: uppercase; letter-spacing: 0.5px;">Overall Margin</div><div style="font-size: 1.4rem; color: #1f4e79; font-weight: 700;">{margin:.2f}%</div></div>', unsafe_allow_html=True)
    
    with col4:
        transactions = summary.get('transactions', 0)
        st.markdown(f'<div style="text-align: center;"><div style="font-size: 0.875rem; color: #6c757d; margin-bottom: 0.5rem; text-transform: uppercase; letter-spacing: 0.5px;">Total Transactions</div><div style="font-size: 1.4rem; color: #1f4e79; font-weight: 700;">{transactions:,}</div></div>', unsafe_allow_html=True)
    
    st.markdown("<div style='margin: 0.25rem 0;'></div>", unsafe_allow_html=True)
    
    st.header("System Overview")
    
    st.markdown("<div style='margin: 0.25rem 0;'></div>", unsafe_allow_html=True)
    
    # Data summary
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Data Summary")
        summary_data = {
            'Metric': ['Products', 'Customers', 'Transactions', 'Transaction Items'],
            'Count': [
                summary.get('products', 0),
                summary.get('customers', 0),
                summary.get('transactions', 0),
                summary.get('transaction_items', 0)
            ]
        }
        st.dataframe(pd.DataFrame(summary_data), use_container_width=True)
    
    with col2:
        st.subheader("Date Range")
        date_range = summary.get('date_range')
        if date_range:
            st.write(f"**Start Date:** {date_range[0].strftime('%Y-%m-%d')}")
            st.write(f"**End Date:** {date_range[1].strftime('%Y-%m-%d')}")
            st.write(f"**Duration:** {(date_range[1] - date_range[0]).days} days")
    
    st.markdown("---")
    
    # Quick insights
    st.subheader("Quick Insights")
    
    # Top products
    top_products = db.get_top_products(limit=5, by='revenue')
    if len(top_products) > 0:
        col1, col2 = st.columns(2)
        
        with col1:
            st.write("**Top 5 Products by Revenue**")
            st.dataframe(top_products[['product_name', 'total_revenue', 'profit_margin']], use_container_width=True)
        
        with col2:
            # Revenue by category
            cat_revenue = db.get_revenue_by_category()
            if len(cat_revenue) > 0:
                fig = px.pie(
                    cat_revenue,
                    values='total_revenue',
                    names='category',
                    title='Revenue by Category'
                )
                st.plotly_chart(fig, use_container_width=True)


def show_revenue_profitability(db, analytics):
    """Display revenue and profitability analysis."""
    st.header("Revenue & Profitability Analysis")
    
    # Overall metrics
    metrics = analytics.calculate_profitability_metrics()
    
    col1, col2, col3 = st.columns(3)
    with col1:
        revenue = metrics.get('total_revenue', 0)
        st.metric("Total Revenue", f"NPR {revenue:,.2f}")
    with col2:
        profit = metrics.get('total_profit', 0)
        st.metric("Total Profit", f"NPR {profit:,.2f}")
    with col3:
        st.metric("Average Margin", f"{metrics.get('avg_margin', 0):.2f}%")
    
    st.markdown("---")
    
    # Category performance
    st.subheader("Performance by Category")
    cat_perf = analytics.get_category_performance()
    
    if len(cat_perf) > 0:
        col1, col2 = st.columns(2)
        
        with col1:
            fig = px.bar(
                cat_perf,
                x='category',
                y='total_revenue',
                title='Revenue by Category',
                labels={'total_revenue': 'Revenue (NPR)', 'category': 'Category'}
            )
            fig.update_xaxes(tickangle=45)
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            fig = px.bar(
                cat_perf,
                x='category',
                y='margin_percentage',
                title='Profit Margin by Category',
                labels={'margin_percentage': 'Margin (%)', 'category': 'Category'},
                color='margin_percentage',
                color_continuous_scale='Greens'
            )
            fig.update_xaxes(tickangle=45)
            st.plotly_chart(fig, use_container_width=True)
        
        st.dataframe(cat_perf, use_container_width=True)
    
    st.markdown("---")
    
    # ABC Analysis
    st.subheader("ABC Product Analysis")
    abc_df = analytics.abc_analysis()
    
    if len(abc_df) > 0:
        col1, col2 = st.columns(2)
        
        with col1:
            abc_summary = abc_df.groupby('abc_class').agg({
                'product_id': 'count',
                'total_revenue': 'sum',
                'total_profit': 'sum'
            }).reset_index()
            abc_summary.columns = ['Class', 'Product Count', 'Total Revenue', 'Total Profit']
            st.dataframe(abc_summary, use_container_width=True)
        
        with col2:
            fig = px.scatter(
                abc_df,
                x='revenue_percentage',
                y='total_profit',
                color='abc_class',
                size='transaction_count',
                hover_data=['product_name'],
                title='ABC Analysis: Revenue vs Profit',
                labels={'revenue_percentage': 'Cumulative Revenue %', 'total_profit': 'Total Profit (NPR)'}
            )
            st.plotly_chart(fig, use_container_width=True)
        
        st.dataframe(abc_df[['product_name', 'category', 'abc_class', 'total_revenue', 'total_profit', 'revenue_percentage']].head(20), use_container_width=True)


def show_customer_analytics(db, analytics):
    """Display customer analytics."""
    st.header("Customer Analytics")
    
    # Customer segments
    st.subheader("Customer Segmentation")
    segments = db.get_customer_segments()
    
    if len(segments) > 0:
        col1, col2 = st.columns(2)
        
        with col1:
            fig = px.bar(
                segments,
                x='income_level',
                y='customer_count',
                title='Customers by Income Level',
                labels={'customer_count': 'Number of Customers', 'income_level': 'Income Level'}
            )
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            fig = px.bar(
                segments,
                x='income_level',
                y='avg_lifetime_value',
                title='Average Lifetime Value by Income Level',
                labels={'avg_lifetime_value': 'Avg Lifetime Value (NPR)', 'income_level': 'Income Level'}
            )
            st.plotly_chart(fig, use_container_width=True)
        
        st.dataframe(segments, use_container_width=True)
    
    st.markdown("---")
    
    # RFM Segmentation
    st.subheader("🎯 RFM Customer Segmentation")
    rfm_segments = analytics.segment_customers()
    
    if rfm_segments:
        segment_summary = []
        for segment_name, segment_df in rfm_segments.items():
            segment_summary.append({
                'Segment': segment_name,
                'Count': len(segment_df),
                'Avg Lifetime Value': segment_df['monetary'].mean() if 'monetary' in segment_df.columns else 0,
                'Avg Visits': segment_df['frequency'].mean() if 'frequency' in segment_df.columns else 0
            })
        
        summary_df = pd.DataFrame(segment_summary)
        st.dataframe(summary_df, use_container_width=True)
        
        # Visualize segments
        if len(segment_summary) > 0:
            fig = px.pie(
                summary_df,
                values='Count',
                names='Segment',
                title='Customer Distribution by RFM Segment'
            )
            st.plotly_chart(fig, use_container_width=True)
    
    st.markdown("---")
    
    # Customer Lifetime Value
    st.subheader("Customer Lifetime Value Analysis")
    clv_df = analytics.calculate_customer_lifetime_value()
    
    if len(clv_df) > 0:
        col1, col2 = st.columns(2)
        
        with col1:
            top_clv = clv_df.nlargest(10, 'clv_12months')
            fig = px.bar(
                top_clv,
                x='customer_id',
                y='clv_12months',
                title='Top 10 Customers by CLV',
                labels={'clv_12months': 'CLV (12 months, NPR)', 'customer_id': 'Customer ID'}
            )
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            fig = px.box(
                clv_df,
                x='income_level',
                y='clv_12months',
                title='CLV Distribution by Income Level',
                labels={'clv_12months': 'CLV (12 months, NPR)', 'income_level': 'Income Level'}
            )
            st.plotly_chart(fig, use_container_width=True)
        
        st.dataframe(clv_df.head(20), use_container_width=True)


def show_product_performance(db, analytics):
    """Display product performance analysis."""
    st.header("Product Performance Analysis")
    
    # Top products
    st.subheader("Top Performing Products")
    
    analysis_type = st.radio("Sort by:", ["Revenue", "Profit"], horizontal=True)
    sort_by = 'revenue' if analysis_type == "Revenue" else 'profit'
    
    top_products = db.get_top_products(limit=20, by=sort_by)
    
    if len(top_products) > 0:
        col1, col2 = st.columns(2)
        
        with col1:
            fig = px.bar(
                top_products.head(10),
                x='product_name',
                y='total_revenue' if sort_by == 'revenue' else 'total_profit',
                title=f'Top 10 Products by {analysis_type}',
                labels={
                    'total_revenue': 'Revenue (NPR)',
                    'total_profit': 'Profit (NPR)',
                    'product_name': 'Product'
                }
            )
            fig.update_xaxes(tickangle=45)
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            fig = px.scatter(
                top_products,
                x='total_revenue',
                y='total_profit',
                size='transaction_count',
                color='profit_margin',
                hover_data=['product_name'],
                title='Revenue vs Profit Analysis',
                labels={
                    'total_revenue': 'Total Revenue (NPR)',
                    'total_profit': 'Total Profit (NPR)',
                    'profit_margin': 'Profit Margin (%)',
                    'transaction_count': 'Transactions'
                },
                color_continuous_scale='Viridis'
            )
            st.plotly_chart(fig, use_container_width=True)
        
        st.dataframe(top_products, use_container_width=True)
    
    st.markdown("---")
    
    # Sales Health Analysis
    st.subheader("Sales Health Analysis")
    show_health = st.checkbox("Show Products Sales Health", value=False)
    
    if show_health:
        # Get all products with performance data
        query = '''
            SELECT 
                pp.product_id,
                pp.product_name,
                pp.category,
                pp.total_revenue,
                pp.total_profit,
                pp.profit_margin,
                pp.transaction_count,
                pp.total_quantity_sold,
                p.perishable,
                p.demand_level
            FROM product_performance pp
            JOIN products p ON pp.product_id = p.product_id
            ORDER BY pp.total_revenue DESC
        '''
        conn = db.get_connection()
        try:
            all_products = pd.read_sql_query(query, conn)
        finally:
            conn.close()
        
        if len(all_products) > 0:
            # Calculate health scores using percentile ranking
            # Health factors: Revenue, Profit Margin, Transaction Count
            def calculate_score(series, q=5):
                """Calculate score from 1-5 based on percentile ranking."""
                percentiles = series.rank(method='min', pct=True)
                scores = (percentiles * (q - 1) + 1).round().astype(int).clip(1, q)
                return scores
            
            all_products['revenue_score'] = calculate_score(all_products['total_revenue'])
            all_products['margin_score'] = calculate_score(all_products['profit_margin'])
            all_products['volume_score'] = calculate_score(all_products['transaction_count'])
            
            # Calculate overall health score (weighted average)
            all_products['health_score'] = (
                all_products['revenue_score'] * 0.4 +
                all_products['margin_score'] * 0.3 +
                all_products['volume_score'] * 0.3
            ).round(1)
            
            # Categorize health status
            def get_health_status(score):
                if score >= 4.0:
                    return 'Excellent'
                elif score >= 3.0:
                    return 'Good'
                elif score >= 2.0:
                    return 'Fair'
                else:
                    return 'Poor'
            
            all_products['health_status'] = all_products['health_score'].apply(get_health_status)
            
            # Display health analysis
            col1, col2, col3, col4 = st.columns(4)
            
            excellent = len(all_products[all_products['health_status'] == 'Excellent'])
            good = len(all_products[all_products['health_status'] == 'Good'])
            fair = len(all_products[all_products['health_status'] == 'Fair'])
            poor = len(all_products[all_products['health_status'] == 'Poor'])
            
            with col1:
                st.metric("Excellent", excellent)
            with col2:
                st.metric("Good", good)
            with col3:
                st.metric("Fair", fair)
            with col4:
                st.metric("Poor", poor)
            
            st.markdown("---")
            
            # Health distribution chart
            health_dist = all_products['health_status'].value_counts()
            fig = px.pie(
                values=health_dist.values,
                names=health_dist.index,
                title='Product Sales Health Distribution',
                color_discrete_map={
                    'Excellent': '#00ff00',
                    'Good': '#90ee90',
                    'Fair': '#ffa500',
                    'Poor': '#ff6b6b'
                }
            )
            st.plotly_chart(fig, use_container_width=True)
            
            st.markdown("---")
            
            # Products by health status
            health_filter = st.selectbox(
                "Filter by Health Status",
                ["All", "Excellent", "Good", "Fair", "Poor"]
            )
            
            if health_filter != "All":
                filtered_products = all_products[all_products['health_status'] == health_filter]
            else:
                filtered_products = all_products
            
            # Display products table
            display_cols = ['product_name', 'category', 'total_revenue', 'total_profit', 
                          'profit_margin', 'transaction_count', 'health_score', 'health_status']
            
            st.dataframe(
                filtered_products[display_cols].sort_values('health_score', ascending=False),
                use_container_width=True
            )
            
            # Health insights
            st.markdown("---")
            st.subheader("Health Insights")
            
            # Top performers
            top_healthy = all_products.nlargest(5, 'health_score')
            st.write("**Top 5 Healthiest Products:**")
            for idx, row in top_healthy.iterrows():
                st.write(f"- {row['product_name']}: Health Score {row['health_score']:.1f} ({row['health_status']})")
            
            # Products needing attention
            poor_products = all_products[all_products['health_status'] == 'Poor']
            if len(poor_products) > 0:
                st.write(f"\n**Products Needing Attention ({len(poor_products)}):**")
                for idx, row in poor_products.head(5).iterrows():
                    st.write(f"- {row['product_name']}: Low health score ({row['health_score']:.1f}) - Consider review")
    
    st.markdown("---")
    
    # Slow movers
    st.subheader("Slow-Moving Products")
    threshold = st.slider("Transaction Threshold", 100, 1000, 500, 50)
    slow_movers = analytics.identify_slow_movers(threshold_transactions=threshold)
    
    if len(slow_movers) > 0:
        st.write(f"Found {len(slow_movers)} slow-moving products")
        
        # Filter perishables
        if 'perishable' in slow_movers.columns:
            perishable_slow = slow_movers[slow_movers['perishable'] == 1]
            if len(perishable_slow) > 0:
                st.warning(f"{len(perishable_slow)} of these are perishable items - consider discounting!")
                st.dataframe(perishable_slow[['product_name', 'category', 'transaction_count', 'total_revenue', 'perishable']], use_container_width=True)
        
        st.dataframe(slow_movers, use_container_width=True)
    else:
        st.success("No slow-moving products found at this threshold!")


def show_basket_analysis(analytics):
    """Display market basket analysis."""
    st.header("Market Basket Analysis")
    
    st.subheader("Frequent Product Pairs")
    
    min_support = st.slider("Minimum Support", 0.001, 0.1, 0.01, 0.001)
    top_n = st.slider("Number of Pairs", 5, 30, 15, 5)
    
    pairs = analytics.market_basket_analysis(min_support=min_support, top_n=top_n)
    
    if pairs:
        pairs_df = pd.DataFrame(pairs, columns=['Product 1', 'Product 2', 'Frequency', 'Support'])
        pairs_df['Support %'] = (pairs_df['Support'] * 100).round(2)
        
        col1, col2 = st.columns(2)
        
        with col1:
            fig = px.bar(
                pairs_df.head(10),
                x='Frequency',
                y='Product 1',
                title='Top 10 Product Pairs',
                orientation='h',
                labels={'Frequency': 'Co-occurrence Frequency'}
            )
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            st.write("**Cross-Selling Opportunities**")
            st.dataframe(
                pairs_df[['Product 1', 'Product 2', 'Frequency', 'Support %']],
                use_container_width=True
            )
        
        st.info("**Insight:** When customers buy Product 1, suggest Product 2 to increase basket size!")
    else:
        st.warning("No frequent pairs found. Try lowering the minimum support threshold.")


def show_time_patterns(db, analytics):
    """Display time-based shopping patterns."""
    st.header("Time-Based Shopping Patterns")
    
    # Hourly patterns
    st.subheader("Hourly Traffic Patterns")
    hourly = db.get_hourly_traffic()
    
    if len(hourly) > 0:
        col1, col2 = st.columns(2)
        
        with col1:
            fig = px.line(
                hourly,
                x='hour',
                y='transaction_count',
                title='Transactions by Hour',
                labels={'transaction_count': 'Number of Transactions', 'hour': 'Hour of Day'},
                markers=True
            )
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            fig = px.line(
                hourly,
                x='hour',
                y='avg_basket',
                title='Average Basket Size by Hour',
                labels={'avg_basket': 'Avg Basket (NPR)', 'hour': 'Hour of Day'},
                markers=True
            )
            st.plotly_chart(fig, use_container_width=True)
        
        st.dataframe(hourly, use_container_width=True)
    
    st.markdown("---")
    
    # Day of week patterns
    st.subheader("Day of Week Patterns")
    dow = db.get_day_of_week_patterns()
    
    if len(dow) > 0:
        col1, col2 = st.columns(2)
        
        with col1:
            fig = px.bar(
                dow,
                x='day_of_week',
                y='transaction_count',
                title='Transactions by Day of Week',
                labels={'transaction_count': 'Number of Transactions', 'day_of_week': 'Day'}
            )
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            fig = px.bar(
                dow,
                x='day_of_week',
                y='total_revenue',
                title='Revenue by Day of Week',
                labels={'total_revenue': 'Revenue (NPR)', 'day_of_week': 'Day'}
            )
            st.plotly_chart(fig, use_container_width=True)
        
        st.dataframe(dow, use_container_width=True)
    
    st.markdown("---")
    
    # Seasonal trends
    st.subheader("Monthly/Seasonal Trends")
    seasonal = analytics.get_seasonal_trends()
    
    if len(seasonal) > 0:
        fig = make_subplots(
            rows=2, cols=1,
            subplot_titles=('Monthly Transactions', 'Monthly Revenue'),
            vertical_spacing=0.1
        )
        
        fig.add_trace(
            go.Scatter(x=seasonal['month'], y=seasonal['transaction_count'], name='Transactions', mode='lines+markers'),
            row=1, col=1
        )
        
        fig.add_trace(
            go.Scatter(x=seasonal['month'], y=seasonal['total_revenue'], name='Revenue', mode='lines+markers'),
            row=2, col=1
        )
        
        fig.update_xaxes(title_text="Month", row=2, col=1)
        fig.update_yaxes(title_text="Count", row=1, col=1)
        fig.update_yaxes(title_text="Revenue (NPR)", row=2, col=1)
        fig.update_layout(height=600, showlegend=True)
        
        st.plotly_chart(fig, use_container_width=True)
        
        st.dataframe(seasonal, use_container_width=True)


def show_recommendations(analytics):
    """Display business recommendations."""
    st.header("Business Recommendations")
    
    # Get most selling item
    top_products_by_quantity = analytics.db.get_top_products(limit=1, by='quantity')
    most_selling_item = top_products_by_quantity.iloc[0]['product_name'] if len(top_products_by_quantity) > 0 else "N/A"
    
    # Get most popular product combination
    top_pairs = analytics.market_basket_analysis(min_support=0.001, top_n=1)
    if top_pairs and len(top_pairs) > 0:
        product1, product2, frequency, support = top_pairs[0]
        most_popular_combination = f"{product1} and {product2}"
    else:
        most_popular_combination = "N/A"
    
    # Display Recommendation section with better spacing
    st.markdown("### Recommendation")
    st.markdown(f"- **Most selling item:** {most_selling_item}")
    st.markdown(f"- **Most popular product combination:** {most_popular_combination}")
    
    st.markdown("<div style='margin: 1.25rem 0;'></div>", unsafe_allow_html=True)
    
    # Display Insights & Suggestions section
    st.markdown("### Insights & Suggestions")
    st.markdown("""
    - These two items are frequently bought together by many customers.
    - Try placing them close to each other on shelves to make it easier for customers to find and grab both.
    - Consider offering a combo pack or bundle discount to encourage customers to buy them together.
    - Promote these items together in flyers, online ads, or store signage for better visibility.
    - This strategy can help increase total basket value and customer satisfaction.
    """)
    
    st.markdown("<div style='margin: 2rem 0;'></div>", unsafe_allow_html=True)
    
    # Additional recommendations
    recommendations = analytics.generate_recommendations()
    
    if recommendations:
        st.subheader("Additional Recommendations")
        for i, rec in enumerate(recommendations, 1):
            priority_color = {
                'High': '🔴',
                'Medium': '🟡',
                'Low': '🟢'
            }.get(rec.get('priority', 'Medium'), '🟡')
            
            with st.expander(f"{priority_color} **{rec.get('title', 'Recommendation')}** - {rec.get('category', 'General')}"):
                st.write(f"**Priority:** {rec.get('priority', 'Medium')}")
                st.write(f"**Description:** {rec.get('description', '')}")
                st.write(f"**Recommended Action:** {rec.get('action', '')}")
    
    st.markdown("<div style='margin: 2rem 0;'></div>", unsafe_allow_html=True)
    
    # Action plan
    st.subheader("90-Day Action Plan")
    
    st.markdown("""
    ### Month 1: Quick Wins
    - ✅ Optimize product placement (high-margin items at eye level)
    - ✅ Implement cross-selling at checkout
    - ✅ Launch breakfast/dinner combos
    - ✅ Train staff on upselling
    
    ### Month 2: Customer Programs
    - ✅ Enhance loyalty program (bonus points on premium items)
    - ✅ SMS promotions to high-value customers
    - ✅ Festival season prep (stock optimization)
    - ✅ Weekend family deals
    
    ### Month 3: Operational Excellence
    - ✅ Dynamic pricing system (markdown perishables)
    - ✅ Inventory optimization (reduce waste by 30%)
    - ✅ Peak hour staffing optimization
    - ✅ Supplier negotiations (improve margins 2-3%)
    """)


def show_prescriptive_insights(db, analytics):
    """Display prescriptive insights with actionable recommendations."""
    st.header("Prescriptive Insights")
    st.markdown("""
    <p style="font-size: 1.1rem; color: #6c757d; margin-bottom: 2rem;">
        Data-driven actionable recommendations to optimize sales, improve profitability, and enhance customer experience.
    </p>
    """, unsafe_allow_html=True)
    
    # Get key metrics
    metrics = analytics.calculate_profitability_metrics()
    top_products = db.get_top_products(limit=10, by='profit')
    slow_movers = analytics.identify_slow_movers(threshold_transactions=500)
    hourly = db.get_hourly_traffic()
    cat_perf = analytics.get_category_performance()
    
    # Revenue Optimization Insights
    st.subheader("Revenue Optimization")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div style="background: linear-gradient(135deg, #e3f2fd 0%, #f0f7ff 100%); 
                    padding: 1.5rem; border-radius: 8px; border-left: 4px solid #2196f3; 
                    margin-bottom: 1rem;">
            <h4 style="color: #1f4e79; margin-top: 0;">Focus on High-Value Products</h4>
            <p style="color: #495057; margin-bottom: 0.5rem;">
                <strong>Action:</strong> Prioritize top 20% products that generate 80% of revenue.
            </p>
            <p style="color: #495057; margin-bottom: 0;">
                <strong>Impact:</strong> Potential 10-15% revenue increase through better inventory allocation.
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        if len(top_products) > 0:
            top_product_names = ', '.join(top_products['product_name'].head(3).tolist())
            st.markdown(f"""
            <div style="background: linear-gradient(135deg, #e8f5e9 0%, #f1f8f4 100%); 
                        padding: 1.5rem; border-radius: 8px; border-left: 4px solid #4caf50; 
                        margin-bottom: 1rem;">
                <h4 style="color: #1f4e79; margin-top: 0;">Top Profit Drivers</h4>
                <p style="color: #495057; margin-bottom: 0.5rem;">
                    <strong>Products:</strong> {top_product_names}
                </p>
                <p style="color: #495057; margin-bottom: 0;">
                    <strong>Strategy:</strong> Increase visibility and cross-selling for these products.
                </p>
            </div>
            """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Profitability Insights
    st.subheader("Profitability Enhancement")
    
    col1, col2 = st.columns(2)
    
    with col1:
        current_margin = metrics.get('overall_margin', 0)
        target_margin = 22.0
        margin_gap = target_margin - current_margin
        
        if margin_gap > 0:
            st.markdown(f"""
            <div style="background: linear-gradient(135deg, #fff3e0 0%, #fff8f0 100%); 
                        padding: 1.5rem; border-radius: 8px; border-left: 4px solid #ff9800; 
                        margin-bottom: 1rem;">
                <h4 style="color: #1f4e79; margin-top: 0;">Margin Improvement Opportunity</h4>
                <p style="color: #495057; margin-bottom: 0.5rem;">
                    <strong>Current Margin:</strong> {current_margin:.2f}%
                </p>
                <p style="color: #495057; margin-bottom: 0.5rem;">
                    <strong>Target Margin:</strong> {target_margin:.2f}%
                </p>
                <p style="color: #495057; margin-bottom: 0;">
                    <strong>Action:</strong> Review pricing for low-margin products, consider bundling strategies.
                </p>
            </div>
            """, unsafe_allow_html=True)
    
    with col2:
        if len(cat_perf) > 0:
            best_category = cat_perf.iloc[0]
            st.markdown(f"""
            <div style="background: linear-gradient(135deg, #f3e5f5 0%, #faf5fb 100%); 
                        padding: 1.5rem; border-radius: 8px; border-left: 4px solid #9c27b0; 
                        margin-bottom: 1rem;">
                <h4 style="color: #1f4e79; margin-top: 0;">Category Performance Leader</h4>
                <p style="color: #495057; margin-bottom: 0.5rem;">
                    <strong>Category:</strong> {best_category['category']}
                </p>
                <p style="color: #495057; margin-bottom: 0.5rem;">
                    <strong>Revenue:</strong> NPR {best_category['total_revenue']:,.0f}
                </p>
                <p style="color: #495057; margin-bottom: 0;">
                    <strong>Action:</strong> Expand product range in this category, apply successful strategies to others.
                </p>
            </div>
            """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Inventory Management Insights
    st.subheader("Inventory Management")
    
    if len(slow_movers) > 0:
        perishable_slow = slow_movers[slow_movers['perishable'] == 1] if 'perishable' in slow_movers.columns else pd.DataFrame()
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown(f"""
            <div style="background: linear-gradient(135deg, #ffebee 0%, #fff5f6 100%); 
                        padding: 1.5rem; border-radius: 8px; border-left: 4px solid #f44336; 
                        margin-bottom: 1rem;">
                <h4 style="color: #1f4e79; margin-top: 0;">Slow-Moving Products Alert</h4>
                <p style="color: #495057; margin-bottom: 0.5rem;">
                    <strong>Count:</strong> {len(slow_movers)} products need attention
                </p>
                <p style="color: #495057; margin-bottom: 0;">
                    <strong>Action:</strong> Implement dynamic pricing, create promotional bundles, or consider discontinuation.
                </p>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            if len(perishable_slow) > 0:
                st.markdown(f"""
                <div style="background: linear-gradient(135deg, #fff3e0 0%, #fff8f0 100%); 
                            padding: 1.5rem; border-radius: 8px; border-left: 4px solid #ff9800; 
                            margin-bottom: 1rem;">
                    <h4 style="color: #1f4e79; margin-top: 0;">Perishable Items Risk</h4>
                    <p style="color: #495057; margin-bottom: 0.5rem;">
                        <strong>At Risk:</strong> {len(perishable_slow)} perishable items
                    </p>
                    <p style="color: #495057; margin-bottom: 0;">
                        <strong>Action:</strong> Immediate discounting (10-20%), markdown schedule, reduce future orders.
                    </p>
                </div>
                """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Customer Engagement Insights
    st.subheader("Customer Engagement")
    
    clv_df = analytics.calculate_customer_lifetime_value()
    if len(clv_df) > 0:
        high_value_customers = clv_df[clv_df['clv_12months'] > clv_df['clv_12months'].quantile(0.75)]
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown(f"""
            <div style="background: linear-gradient(135deg, #e1f5fe 0%, #f0f9ff 100%); 
                        padding: 1.5rem; border-radius: 8px; border-left: 4px solid #03a9f4; 
                        margin-bottom: 1rem;">
                <h4 style="color: #1f4e79; margin-top: 0;">High-Value Customer Segment</h4>
                <p style="color: #495057; margin-bottom: 0.5rem;">
                    <strong>Count:</strong> {len(high_value_customers)} customers (Top 25%)
                </p>
                <p style="color: #495057; margin-bottom: 0;">
                    <strong>Action:</strong> VIP program, personalized offers, priority support, exclusive products.
                </p>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            avg_clv = clv_df['clv_12months'].mean()
            st.markdown(f"""
            <div style="background: linear-gradient(135deg, #e8f5e9 0%, #f1f8f4 100%); 
                        padding: 1.5rem; border-radius: 8px; border-left: 4px solid #4caf50; 
                        margin-bottom: 1rem;">
                <h4 style="color: #1f4e79; margin-top: 0;">Customer Lifetime Value</h4>
                <p style="color: #495057; margin-bottom: 0.5rem;">
                    <strong>Average CLV:</strong> NPR {avg_clv:,.0f} (12 months)
                </p>
                <p style="color: #495057; margin-bottom: 0;">
                    <strong>Action:</strong> Focus retention efforts, increase engagement frequency, upsell opportunities.
                </p>
            </div>
            """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Operational Insights
    st.subheader("Operational Optimization")
    
    if len(hourly) > 0:
        peak_hour = hourly.loc[hourly['transaction_count'].idxmax()]
        peak_hour_num = int(peak_hour['hour'])
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown(f"""
            <div style="background: linear-gradient(135deg, #f3e5f5 0%, #faf5fb 100%); 
                        padding: 1.5rem; border-radius: 8px; border-left: 4px solid #9c27b0; 
                        margin-bottom: 1rem;">
                <h4 style="color: #1f4e79; margin-top: 0;">Peak Hour Optimization</h4>
                <p style="color: #495057; margin-bottom: 0.5rem;">
                    <strong>Peak Hour:</strong> {peak_hour_num}:00 ({int(peak_hour['transaction_count'])} transactions)
                </p>
                <p style="color: #495057; margin-bottom: 0;">
                    <strong>Action:</strong> Increase staff by 30-50%, open additional checkout lanes, pre-stock popular items.
                </p>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            avg_basket = peak_hour['avg_basket']
            st.markdown(f"""
            <div style="background: linear-gradient(135deg, #e3f2fd 0%, #f0f7ff 100%); 
                        padding: 1.5rem; border-radius: 8px; border-left: 4px solid #2196f3; 
                        margin-bottom: 1rem;">
                <h4 style="color: #1f4e79; margin-top: 0;">Basket Size Enhancement</h4>
                <p style="color: #495057; margin-bottom: 0.5rem;">
                    <strong>Peak Hour Basket:</strong> NPR {avg_basket:,.0f}
                </p>
                <p style="color: #495057; margin-bottom: 0;">
                    <strong>Action:</strong> Strategic product placement, impulse buy displays, checkout cross-selling.
                </p>
            </div>
            """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Implementation Priority Matrix
    st.subheader("Implementation Priority Matrix")
    
    priority_actions = [
        {
            'priority': 'High',
            'action': 'Address slow-moving perishables',
            'impact': 'High',
            'effort': 'Low',
            'timeline': 'Immediate'
        },
        {
            'priority': 'High',
            'action': 'Optimize peak hour staffing',
            'impact': 'High',
            'effort': 'Medium',
            'timeline': 'Week 1'
        },
        {
            'priority': 'High',
            'action': 'Implement dynamic pricing for slow movers',
            'impact': 'Medium',
            'effort': 'Low',
            'timeline': 'Week 1-2'
        },
        {
            'priority': 'Medium',
            'action': 'Create product bundles (top sellers)',
            'impact': 'High',
            'effort': 'Medium',
            'timeline': 'Week 2-3'
        },
        {
            'priority': 'Medium',
            'action': 'Enhance loyalty program for high-value customers',
            'impact': 'Medium',
            'effort': 'Medium',
            'timeline': 'Month 1'
        },
        {
            'priority': 'Low',
            'action': 'Supplier negotiations for better margins',
            'impact': 'Medium',
            'effort': 'High',
            'timeline': 'Month 2-3'
        }
    ]
    
    priority_df = pd.DataFrame(priority_actions)
    
    # Display priority matrix
    for priority_level in ['High', 'Medium', 'Low']:
        priority_items = priority_df[priority_df['priority'] == priority_level]
        if len(priority_items) > 0:
            st.markdown(f"### {priority_level} Priority Actions")
            for idx, row in priority_items.iterrows():
                st.markdown(f"""
                <div style="background: #f8f9fa; padding: 1rem; border-radius: 6px; margin-bottom: 0.5rem; border-left: 3px solid {'#f44336' if priority_level == 'High' else '#ff9800' if priority_level == 'Medium' else '#9e9e9e'};">
                    <strong>{row['action']}</strong><br>
                    <small style="color: #6c757d;">Impact: {row['impact']} | Effort: {row['effort']} | Timeline: {row['timeline']}</small>
                </div>
                """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Expected Outcomes
    st.subheader("Expected Outcomes")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div style="text-align: center; padding: 1.5rem; background: linear-gradient(135deg, #e8f5e9 0%, #f1f8f4 100%); 
                    border-radius: 8px; border: 2px solid #4caf50;">
            <h3 style="color: #1f4e79; margin-top: 0;">Revenue</h3>
            <p style="font-size: 1.5rem; font-weight: 700; color: #4caf50; margin: 0;">+10-15%</p>
            <p style="color: #6c757d; margin-top: 0.5rem;">Within 3 months</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div style="text-align: center; padding: 1.5rem; background: linear-gradient(135deg, #e3f2fd 0%, #f0f7ff 100%); 
                    border-radius: 8px; border: 2px solid #2196f3;">
            <h3 style="color: #1f4e79; margin-top: 0;">Profit Margin</h3>
            <p style="font-size: 1.5rem; font-weight: 700; color: #2196f3; margin: 0;">+2-3%</p>
            <p style="color: #6c757d; margin-top: 0.5rem;">Within 6 months</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div style="text-align: center; padding: 1.5rem; background: linear-gradient(135deg, #fff3e0 0%, #fff8f0 100%); 
                    border-radius: 8px; border: 2px solid #ff9800;">
            <h3 style="color: #1f4e79; margin-top: 0;">Customer Retention</h3>
            <p style="font-size: 1.5rem; font-weight: 700; color: #ff9800; margin: 0;">+15-20%</p>
            <p style="color: #6c757d; margin-top: 0.5rem;">Within 3 months</p>
        </div>
        """, unsafe_allow_html=True)


def show_sales_ranking(db, analytics):
    """Display monthly sales ranking and trends."""
    st.header("Sales Ranking")
    
    # Get monthly trends
    seasonal = analytics.get_seasonal_trends()
    
    if len(seasonal) > 0:
        # Sort by revenue to get top month
        monthly_ranking = seasonal.sort_values('total_revenue', ascending=False).copy()
        monthly_ranking['rank'] = range(1, len(monthly_ranking) + 1)
        monthly_ranking['month_name'] = monthly_ranking['month'].apply(
            lambda x: pd.Timestamp(2025, int(x), 1).strftime('%B %Y')
        )
        
        # Top Performing Month Analysis - MOVED TO TOP
        st.subheader("Top Performing Month Analysis")
        
        top_month = monthly_ranking.iloc[0]
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.markdown(f"""
            <div style="text-align: center; padding: 1rem; background: linear-gradient(135deg, #e8f5e9 0%, #f1f8f4 100%); 
                        border-radius: 8px; border: 2px solid #4caf50; box-shadow: 0 2px 4px rgba(0,0,0,0.1); margin-bottom: 0;">
                <div style="font-size: 0.875rem; color: #6c757d; margin-bottom: 0.25rem; font-weight: 500;">Best Month</div>
                <div style="font-size: 1.5rem; font-weight: 700; color: #1f4e79;">{top_month['month_name']}</div>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown(f"""
            <div style="text-align: center; padding: 1rem; background: linear-gradient(135deg, #e3f2fd 0%, #f0f7ff 100%); 
                        border-radius: 8px; border: 2px solid #2196f3; box-shadow: 0 2px 4px rgba(0,0,0,0.1); margin-bottom: 0;">
                <div style="font-size: 0.875rem; color: #6c757d; margin-bottom: 0.25rem; font-weight: 500;">Revenue</div>
                <div style="font-size: 1.5rem; font-weight: 700; color: #1f4e79;">NPR {top_month['total_revenue']:,.0f}</div>
            </div>
            """, unsafe_allow_html=True)
        
        with col3:
            st.markdown(f"""
            <div style="text-align: center; padding: 1rem; background: linear-gradient(135deg, #fff3e0 0%, #fff8f0 100%); 
                        border-radius: 8px; border: 2px solid #ff9800; box-shadow: 0 2px 4px rgba(0,0,0,0.1); margin-bottom: 0;">
                <div style="font-size: 0.875rem; color: #6c757d; margin-bottom: 0.25rem; font-weight: 500;">Transactions</div>
                <div style="font-size: 1.5rem; font-weight: 700; color: #1f4e79;">{int(top_month['transaction_count']):,}</div>
            </div>
            """, unsafe_allow_html=True)
        
        with col4:
            st.markdown(f"""
            <div style="text-align: center; padding: 1rem; background: linear-gradient(135deg, #f3e5f5 0%, #faf5fb 100%); 
                        border-radius: 8px; border: 2px solid #9c27b0; box-shadow: 0 2px 4px rgba(0,0,0,0.1); margin-bottom: 0;">
                <div style="font-size: 0.875rem; color: #6c757d; margin-bottom: 0.25rem; font-weight: 500;">Avg Basket</div>
                <div style="font-size: 1.5rem; font-weight: 700; color: #1f4e79;">NPR {top_month['avg_basket']:,.0f}</div>
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown("<div style='margin: 0.75rem 0;'></div>", unsafe_allow_html=True)
        
        # Monthly Sales Ranking
        st.subheader("Monthly Sales Ranking")
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Ranking table
            display_cols = ['rank', 'month_name', 'total_revenue', 'transaction_count', 'avg_basket', 'unique_customers']
            ranking_display = monthly_ranking[display_cols].copy()
            ranking_display.columns = ['Rank', 'Month', 'Total Revenue (NPR)', 'Transactions', 'Avg Basket (NPR)', 'Unique Customers']
            ranking_display['Total Revenue (NPR)'] = ranking_display['Total Revenue (NPR)'].apply(lambda x: f"{x:,.2f}")
            ranking_display['Avg Basket (NPR)'] = ranking_display['Avg Basket (NPR)'].apply(lambda x: f"{x:,.2f}")
            
            st.dataframe(ranking_display, use_container_width=True, hide_index=True)
        
        with col2:
            # Ranking visualization
            fig = px.bar(
                monthly_ranking,
                x='month_name',
                y='total_revenue',
                title='Monthly Sales Ranking by Revenue',
                labels={'total_revenue': 'Revenue (NPR)', 'month_name': 'Month'},
                color='total_revenue',
                color_continuous_scale='Blues'
            )
            fig.update_xaxes(tickangle=45)
            fig.update_layout(showlegend=False)
            st.plotly_chart(fig, use_container_width=True)
        
        st.markdown("---")
        
        # Month-over-Month Growth
        st.subheader("Month-over-Month Growth")
        
        monthly_ranking_sorted = seasonal.sort_values('month').copy()
        monthly_ranking_sorted['revenue_growth'] = monthly_ranking_sorted['total_revenue'].pct_change() * 100
        monthly_ranking_sorted['transaction_growth'] = monthly_ranking_sorted['transaction_count'].pct_change() * 100
        monthly_ranking_sorted['month_name'] = monthly_ranking_sorted['month'].apply(
            lambda x: pd.Timestamp(2025, int(x), 1).strftime('%B')
        )
        
        col1, col2 = st.columns(2)
        
        with col1:
            fig = px.line(
                monthly_ranking_sorted,
                x='month_name',
                y='revenue_growth',
                title='Revenue Growth Rate (%)',
                labels={'revenue_growth': 'Growth %', 'month_name': 'Month'},
                markers=True
            )
            fig.add_hline(y=0, line_dash="dash", line_color="gray")
            fig.update_traces(line_color='#1f4e79', line_width=3)
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            fig = px.line(
                monthly_ranking_sorted,
                x='month_name',
                y='transaction_growth',
                title='Transaction Count Growth Rate (%)',
                labels={'transaction_growth': 'Growth %', 'month_name': 'Month'},
                markers=True
            )
            fig.add_hline(y=0, line_dash="dash", line_color="gray")
            fig.update_traces(line_color='#2d5f8f', line_width=3)
            st.plotly_chart(fig, use_container_width=True)
        
        st.markdown("---")
        
        # Category Performance Ranking
        st.subheader("Category Performance Ranking")
        
        cat_perf = analytics.get_category_performance()
        if len(cat_perf) > 0:
            cat_ranking = cat_perf.sort_values('total_revenue', ascending=False).copy()
            cat_ranking['rank'] = range(1, len(cat_ranking) + 1)
            
            col1, col2 = st.columns(2)
            
            with col1:
                fig = px.bar(
                    cat_ranking,
                    x='category',
                    y='total_revenue',
                    title='Category Revenue Ranking',
                    labels={'total_revenue': 'Revenue (NPR)', 'category': 'Category'},
                    color='total_revenue',
                    color_continuous_scale='Blues'
                )
                fig.update_xaxes(tickangle=45)
                fig.update_layout(showlegend=False)
                st.plotly_chart(fig, use_container_width=True)
            
            with col2:
                # Top 5 categories table
                top_cats = cat_ranking.head(5)[['rank', 'category', 'total_revenue', 'margin_percentage']].copy()
                top_cats.columns = ['Rank', 'Category', 'Revenue (NPR)', 'Margin %']
                top_cats['Revenue (NPR)'] = top_cats['Revenue (NPR)'].apply(lambda x: f"{x:,.2f}")
                top_cats['Margin %'] = top_cats['Margin %'].apply(lambda x: f"{x:.2f}%")
                st.dataframe(top_cats, use_container_width=True, hide_index=True)
        
        st.markdown("---")
        
        # Key Insights
        st.subheader("Key Insights")
        
        insights = []
        
        # Best month insight
        insights.append(f"**Best Performing Month:** {top_month['month_name']} generated NPR {top_month['total_revenue']:,.0f} in revenue")
        
        # Growth insights
        if len(monthly_ranking_sorted) > 1:
            avg_growth = monthly_ranking_sorted['revenue_growth'].mean()
            if avg_growth > 0:
                insights.append(f"**Positive Trend:** Average monthly growth of {avg_growth:.1f}%")
            else:
                insights.append(f"**Attention Needed:** Average monthly decline of {abs(avg_growth):.1f}%")
        
        # Category insights
        if len(cat_ranking) > 0:
            top_category = cat_ranking.iloc[0]
            insights.append(f"**Top Category:** {top_category['category']} leads with NPR {top_category['total_revenue']:,.0f} revenue")
        
        for insight in insights:
            st.markdown(f"- {insight}")


if __name__ == "__main__":
    main()

