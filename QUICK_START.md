# Quick Start Guide

## 🚀 Get Started in 5 Minutes

### Step 1: Install Python
Ensure Python 3.8+ is installed:
```bash
python --version
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Verify Data Files
Check that these files exist in the `data/` folder:
- ✅ grocery_customers.csv
- ✅ grocery_products_catalog.csv
- ✅ grocery_transactions.csv
- ✅ grocery_transaction_items.csv
- ✅ grocery_product_performance.csv

### Step 4: Run the System
```bash
streamlit run frontend/dashboard.py
```

The dashboard will open automatically in your browser at `http://localhost:8501`

### Step 5: Explore!
- Click through different sections in the sidebar
- Interact with charts and visualizations
- Review recommendations

---

## 🎯 What You'll See

1. **Overview Dashboard**: System summary and key metrics
2. **Revenue & Profitability**: Financial performance analysis
3. **Customer Analytics**: Customer segmentation and CLV
4. **Product Performance**: Top products and slow movers
5. **Market Basket Analysis**: Product associations
6. **Time-Based Patterns**: Shopping patterns by time
7. **Recommendations**: Actionable business insights

---

## ⚠️ Troubleshooting

### Issue: "Module not found"
**Solution**: Install dependencies:
```bash
pip install -r requirements.txt
```

### Issue: "File not found" errors
**Solution**: Ensure CSV files are in the `data/` directory

### Issue: Dashboard won't start
**Solution**: Check if port 8501 is available, or use:
```bash
streamlit run frontend/dashboard.py --server.port 8502
```

### Issue: Database errors
**Solution**: Delete `grocery_mart.db` and restart (it will be recreated)

---

## 📚 Next Steps

1. Read the full [README.md](README.md) for detailed documentation
2. Review [SYSTEM_DESIGN.md](docs/SYSTEM_DESIGN.md) for architecture
3. Check [METHODOLOGY.md](docs/METHODOLOGY.md) for research approach

---

**Happy Analyzing! 🛒📊**

