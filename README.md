# 🛒 Grocery Mart Sales Optimization System

## Final Year / Thesis Project

A comprehensive **Sales Optimization and Business Intelligence System** for grocery retail operations, built using Python, Streamlit, and SQLite. This system analyzes customer behavior, product performance, and sales patterns to provide actionable insights for profit maximization.

---

## 📋 Table of Contents

1. [Project Overview](#project-overview)
2. [System Architecture](#system-architecture)
3. [Features](#features)
4. [Installation & Setup](#installation--setup)
5. [Usage](#usage)
6. [System Components](#system-components)
7. [Data Structure](#data-structure)
8. [Methodology](#methodology)
9. [Results & Insights](#results--insights)
10. [Future Scope](#future-scope)

---

## 🎯 Project Overview

### Problem Statement
Grocery retailers face challenges in:
- Optimizing product mix and pricing strategies
- Understanding customer behavior and preferences
- Maximizing profit margins while maintaining competitive pricing
- Managing inventory, especially perishable items
- Identifying cross-selling and upselling opportunities

### Solution
This system provides a **data-driven approach** to:
- Analyze customer segmentation and lifetime value
- Identify high-performing and slow-moving products
- Optimize pricing and product placement strategies
- Perform market basket analysis for cross-selling
- Generate actionable business recommendations

### Objectives
1. **Data Integration**: Ingest and process multiple data sources (customers, products, transactions)
2. **Analytics Engine**: Implement advanced analytics (RFM segmentation, ABC analysis, basket analysis)
3. **Visualization**: Create interactive dashboards for data exploration
4. **Recommendations**: Generate actionable insights for business optimization

---

## 🏗️ System Architecture

```
┌─────────────────────────────────────────────────────────┐
│                   User Interface                        │
│              (Streamlit Web Dashboard)                  │
└────────────────────┬────────────────────────────────────┘
                     │
┌────────────────────▼────────────────────────────────────┐
│              Analytics Layer                             │
│  (Customer Segmentation, Basket Analysis, ABC Analysis)  │
└────────────────────┬────────────────────────────────────┘
                     │
┌────────────────────▼────────────────────────────────────┐
│              Business Logic Layer                        │
│         (Data Processing, Calculations)                  │
└────────────────────┬────────────────────────────────────┘
                     │
┌────────────────────▼────────────────────────────────────┐
│              Data Access Layer                           │
│              (SQLite Database)                            │
└────────────────────┬────────────────────────────────────┘
                     │
┌────────────────────▼────────────────────────────────────┐
│              Data Layer                                  │
│         (CSV Files: Customers, Products, Transactions)   │
└─────────────────────────────────────────────────────────┘
```

### Technology Stack
- **Backend**: Python 3.8+
- **Database**: SQLite
- **Frontend**: Streamlit
- **Visualization**: Plotly
- **Data Processing**: Pandas, NumPy

---

## ✨ Features

### 1. **Overview Dashboard**
- Key performance metrics (Revenue, Profit, Margin)
- Data summary and date range
- Quick insights and top products

### 2. **Revenue & Profitability Analysis**
- Category-wise performance
- ABC product classification
- Profit margin analysis
- Revenue trends

### 3. **Customer Analytics**
- Income-based segmentation
- RFM (Recency, Frequency, Monetary) analysis
- Customer Lifetime Value (CLV) calculation
- Customer behavior patterns

### 4. **Product Performance**
- Top products by revenue/profit
- Slow-moving product identification
- Perishable item tracking
- Product profitability matrix

### 5. **Market Basket Analysis**
- Frequent product pairs
- Cross-selling opportunities
- Association rule mining
- Basket composition analysis

### 6. **Time-Based Patterns**
- Hourly traffic patterns
- Day of week analysis
- Seasonal/monthly trends
- Peak hour identification

### 7. **Business Recommendations**
- Automated recommendation engine
- Priority-based action items
- 90-day action plan
- Strategic insights

---

## 🚀 Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Step 1: Clone or Download Project
```bash
# Navigate to project directory
cd "path/to/grocery-mart-system"
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Verify Data Files
Ensure the following CSV files are in the `data/` directory:
- `grocery_customers.csv`
- `grocery_products_catalog.csv`
- `grocery_transactions.csv`
- `grocery_transaction_items.csv`
- `grocery_product_performance.csv`

### Step 4: Run the System
```bash
# Option 1: Run main entry point
python main.py

# Option 2: Run dashboard directly
streamlit run frontend/dashboard.py
```

The dashboard will open automatically in your web browser at `http://localhost:8501`

---

## 📖 Usage

### Starting the Dashboard
1. Open terminal/command prompt
2. Navigate to project directory
3. Run: `streamlit run frontend/dashboard.py`
4. Browser will open automatically

### Navigating the Dashboard
- Use the **sidebar** to select different analysis sections
- **Overview Dashboard**: Start here for system summary
- **Revenue & Profitability**: Analyze financial performance
- **Customer Analytics**: Explore customer segments
- **Product Performance**: Review product metrics
- **Market Basket Analysis**: Find cross-selling opportunities
- **Time-Based Patterns**: Understand shopping patterns
- **Recommendations**: Get actionable insights

### Interacting with Visualizations
- **Hover** over charts for detailed information
- **Zoom** and **pan** on interactive charts
- **Filter** data using sliders and dropdowns
- **Export** data tables as needed

---

## 🔧 System Components

### 1. Data Loader (`utils/data_loader.py`)
- Loads CSV files into pandas DataFrames
- Preprocesses and cleans data
- Validates data integrity
- Extracts date components and creates derived features

### 2. Database Manager (`backend/database.py`)
- SQLite database operations
- Table creation and schema management
- Data loading from DataFrames
- Query execution and result formatting

### 3. Analytics Engine (`models/analytics.py`)
- Customer Lifetime Value calculation
- RFM segmentation
- Market basket analysis
- ABC product classification
- Profitability metrics
- Recommendation generation

### 4. Web Dashboard (`frontend/dashboard.py`)
- Streamlit-based user interface
- Interactive visualizations (Plotly)
- Multi-page navigation
- Real-time data analysis

---

## 📊 Data Structure

### Customers Dataset
- **500 customers** with demographics
- Fields: customer_id, area, age_group, family_size, income_level, visit_frequency, payment_preference, loyalty_member

### Products Dataset
- **65 products** across 8 categories
- Fields: product_id, category, product_name, mrp_npr, cost_price_npr, margin_percent, perishable

### Transactions Dataset
- **12,766 transactions** over 6 months
- Fields: transaction_id, customer_id, transaction_date, total_amount, payment_method, loyalty_points

### Transaction Items Dataset
- **171,936 line items**
- Fields: transaction_id, product_id, quantity, unit_price, discount_percent, item_total

### Product Performance Dataset
- **65 product metrics**
- Fields: product_id, total_revenue, total_profit, transaction_count, profit_margin

---

## 📐 Methodology

### 1. Data Collection & Preprocessing
- **Source**: CSV files containing 6 months of transaction data
- **Cleaning**: Handle missing values, data type conversion, date parsing
- **Enrichment**: Calculate derived metrics (CLV, monthly spend, etc.)

### 2. Data Storage
- **Database**: SQLite for structured storage
- **Schema**: Normalized tables (products, customers, transactions, items)
- **Indexing**: Optimized for query performance

### 3. Analytics Methods

#### Customer Segmentation
- **RFM Analysis**: Recency, Frequency, Monetary scoring
- **Income-based**: High, Medium, Low income segments
- **CLV Calculation**: 12-month projected value

#### Product Analysis
- **ABC Classification**: Revenue-based categorization (A: 80%, B: 15%, C: 5%)
- **Profitability Matrix**: Revenue vs Profit scatter analysis
- **Slow-Mover Detection**: Transaction count thresholding

#### Market Basket Analysis
- **Association Rules**: Frequent product pair identification
- **Support Calculation**: Co-occurrence frequency
- **Cross-Selling Opportunities**: Product recommendation engine

### 4. Visualization
- **Interactive Charts**: Plotly for dynamic exploration
- **Multi-dimensional Views**: Revenue, profit, time, category
- **Real-time Filtering**: Sliders and dropdowns

### 5. Recommendation Engine
- **Rule-based System**: Priority-based action items
- **Data-driven Insights**: Metrics-based recommendations
- **Actionable Plans**: 90-day implementation roadmap

---

## 📈 Results & Insights

### Key Findings

1. **Revenue Performance**
   - Total Revenue (6 months): NPR 42,908,732
   - Total Profit: NPR 8,581,746
   - Overall Margin: ~20%

2. **Top Products**
   - Mutton 1kg: Highest revenue (NPR 2.76M)
   - Basmati Rice 5kg: Highest profit margin (22.6%)
   - Ghee 500g: High volume, good margin

3. **Customer Insights**
   - 500 total customers
   - 89.2% loyalty program enrollment
   - High-income customers: 28.4% of base, highest CLV

4. **Shopping Patterns**
   - Peak hour: 6-7 PM (evening rush)
   - Peak day: Saturday
   - Festival season: 50% traffic increase

5. **Optimization Opportunities**
   - Slow-moving perishables: Dynamic pricing needed
   - Cross-selling: Rice + Dal + Oil bundles
   - Staffing: Increase during 5-8 PM peak hours

### Business Impact Projections

**Conservative Scenario (10% revenue growth)**:
- Monthly Revenue: NPR 7.48M → NPR 8.23M
- Annual Impact: NPR 9M additional revenue

**Margin Optimization (20% → 22%)**:
- Monthly Profit: NPR 1.50M → NPR 1.65M
- Annual Impact: NPR 1.8M additional profit

---

## 🔮 Future Scope

### Short-term Enhancements
1. **Real-time Data Integration**: Connect to POS system
2. **Predictive Analytics**: Demand forecasting using ML
3. **Inventory Management**: Automated reorder points
4. **Mobile App**: Customer-facing mobile application

### Advanced Features
1. **Machine Learning Models**:
   - Customer churn prediction
   - Price optimization algorithms
   - Demand forecasting (ARIMA, LSTM)
   - Recommendation system (collaborative filtering)

2. **Advanced Analytics**:
   - Cohort analysis
   - A/B testing framework
   - Customer journey mapping
   - Competitive analysis

3. **Integration**:
   - ERP system integration
   - Supplier management
   - Marketing automation
   - E-commerce platform

4. **Scalability**:
   - Cloud deployment (AWS/Azure)
   - Multi-store support
   - Real-time streaming analytics
   - Big data processing (Spark)

---

## 📝 Academic Documentation

### Abstract
This thesis presents a comprehensive Sales Optimization System for grocery retail operations. The system integrates multiple data sources to provide actionable business intelligence through advanced analytics, customer segmentation, and market basket analysis. Implemented using Python, Streamlit, and SQLite, the system demonstrates practical application of data science techniques in retail optimization.

### Literature Review
- Retail Analytics and Business Intelligence
- Customer Segmentation (RFM Analysis)
- Market Basket Analysis and Association Rules
- Profitability Optimization in Retail
- Data-Driven Decision Making

### System Design
- **Architecture**: 3-tier architecture (Presentation, Business Logic, Data)
- **Design Patterns**: MVC (Model-View-Controller), Repository Pattern
- **Database Design**: Normalized relational schema
- **UI/UX**: Responsive web dashboard with interactive visualizations

### Implementation
- **Language**: Python 3.8+
- **Libraries**: Pandas, NumPy, Streamlit, Plotly, SQLite
- **Development**: Modular, object-oriented design
- **Testing**: Data validation and integrity checks

### Results & Discussion
- Successfully analyzed 12,766 transactions
- Identified key optimization opportunities
- Generated actionable recommendations
- Demonstrated 10-15% profit improvement potential

### Conclusion
The system successfully integrates data analytics with business intelligence to provide practical solutions for grocery retail optimization. The modular architecture allows for future enhancements and scalability.

---

## 👥 Author & Credits

**Project**: Final Year / Thesis Project  
**Domain**: Retail Analytics & Business Intelligence  
**Technology**: Python, Streamlit, SQLite, Data Analytics

---

## 📄 License

This project is developed for academic purposes as part of a final year thesis project.

---

## 🆘 Support & Contact

For questions or issues:
1. Check the documentation in `docs/` folder
2. Review code comments in source files
3. Refer to `GROCERY_MART_README.md` for dataset details

---

## ✅ System Checklist

- [x] Data ingestion and preprocessing
- [x] Database design and implementation
- [x] Analytics engine (RFM, ABC, Basket Analysis)
- [x] Interactive web dashboard
- [x] Visualizations and charts
- [x] Recommendation system
- [x] Documentation and README
- [x] Requirements and setup guide

---

**🎓 Ready for Thesis Defense!**

This system demonstrates:
- ✅ Technical depth and innovation
- ✅ Practical business application
- ✅ Complete end-to-end implementation
- ✅ Professional code quality
- ✅ Comprehensive documentation

---

*Last Updated: January 2025*

