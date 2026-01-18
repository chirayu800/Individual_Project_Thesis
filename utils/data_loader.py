"""
Data Loading and Preprocessing Module
======================================
Handles data ingestion, cleaning, and validation for the Grocery Mart system.
"""

import pandas as pd
import numpy as np
from pathlib import Path
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')


class DataLoader:
    """Handles loading and preprocessing of grocery mart datasets."""
    
    def __init__(self, data_dir='data'):
        """
        Initialize DataLoader.
        
        Args:
            data_dir (str): Directory containing CSV files
        """
        self.data_dir = Path(data_dir)
        self.products = None
        self.customers = None
        self.transactions = None
        self.transaction_items = None
        self.product_performance = None
        
    def load_all_data(self):
        """Load all CSV files into memory."""
        try:
            print("Loading datasets...")
            
            # Load products catalog
            self.products = pd.read_csv(self.data_dir / 'grocery_products_catalog.csv')
            print(f"✓ Products: {len(self.products)} records")
            
            # Load customers
            self.customers = pd.read_csv(self.data_dir / 'grocery_customers.csv')
            print(f"✓ Customers: {len(self.customers)} records")
            
            # Load transactions
            self.transactions = pd.read_csv(self.data_dir / 'grocery_transactions.csv')
            self.transactions['transaction_date'] = pd.to_datetime(self.transactions['transaction_date'])
            print(f"✓ Transactions: {len(self.transactions):,} records")
            
            # Load transaction items
            self.transaction_items = pd.read_csv(self.data_dir / 'grocery_transaction_items.csv')
            print(f"✓ Transaction Items: {len(self.transaction_items):,} records")
            
            # Load product performance
            self.product_performance = pd.read_csv(self.data_dir / 'grocery_product_performance.csv')
            print(f"✓ Product Performance: {len(self.product_performance)} records")
            
            print("\nAll datasets loaded successfully!")
            return True
            
        except Exception as e:
            print(f"Error loading data: {str(e)}")
            return False
    
    def preprocess_data(self):
        """Clean and preprocess loaded data."""
        print("\nPreprocessing data...")
        
        # Preprocess transactions
        if self.transactions is not None:
            # Extract date components
            self.transactions['year'] = self.transactions['transaction_date'].dt.year
            self.transactions['month'] = self.transactions['transaction_date'].dt.month
            self.transactions['day'] = self.transactions['transaction_date'].dt.day
            self.transactions['weekday'] = self.transactions['transaction_date'].dt.dayofweek
            
            # Create time segments
            self.transactions['is_weekend'] = self.transactions['weekday'].isin([5, 6])
            self.transactions['is_peak_hour'] = self.transactions['hour'].between(17, 19)
            
        # Merge transaction items with product info
        if self.transaction_items is not None and self.products is not None:
            self.transaction_items = self.transaction_items.merge(
                self.products[['product_id', 'product_name', 'category', 'subcategory', 
                              'perishable', 'local_product']],
                on='product_id',
                how='left'
            )
        
        # Calculate customer metrics
        if self.transactions is not None and self.customers is not None:
            customer_metrics = self.transactions.groupby('customer_id').agg({
                'total_amount': ['sum', 'mean', 'count'],
                'num_items': 'mean',
                'loyalty_points_earned': 'sum'
            }).reset_index()
            
            customer_metrics.columns = ['customer_id', 'total_spent', 'avg_basket', 
                                       'visit_count', 'avg_items', 'total_points']
            
            self.customers = self.customers.merge(customer_metrics, on='customer_id', how='left')
            self.customers['customer_lifetime_value'] = self.customers['total_spent']
            self.customers['avg_monthly_spend'] = self.customers['total_spent'] / self.customers['months_shopping'].clip(lower=1)
        
        print("✓ Data preprocessing complete!")
        return True
    
    def get_data_summary(self):
        """Get summary statistics of loaded data."""
        summary = {
            'products': len(self.products) if self.products is not None else 0,
            'customers': len(self.customers) if self.customers is not None else 0,
            'transactions': len(self.transactions) if self.transactions is not None else 0,
            'transaction_items': len(self.transaction_items) if self.transaction_items is not None else 0,
            'date_range': None,
            'total_revenue': 0,
            'total_profit': 0
        }
        
        if self.transactions is not None:
            summary['date_range'] = (
                self.transactions['transaction_date'].min(),
                self.transactions['transaction_date'].max()
            )
            summary['total_revenue'] = self.transactions['total_amount'].sum()
        
        if self.product_performance is not None:
            summary['total_profit'] = self.product_performance['total_profit'].sum()
        
        return summary
    
    def validate_data(self):
        """Validate data integrity."""
        print("\nValidating data...")
        issues = []
        
        # Check for missing critical columns
        if self.products is not None:
            required_cols = ['product_id', 'product_name', 'category', 'mrp_npr', 'cost_price_npr']
            missing = [col for col in required_cols if col not in self.products.columns]
            if missing:
                issues.append(f"Products missing columns: {missing}")
        
        if self.transactions is not None:
            required_cols = ['transaction_id', 'customer_id', 'transaction_date', 'total_amount']
            missing = [col for col in required_cols if col not in self.transactions.columns]
            if missing:
                issues.append(f"Transactions missing columns: {missing}")
        
        # Check for null values in critical fields
        if self.transactions is not None:
            null_customers = self.transactions['customer_id'].isna().sum()
            if null_customers > 0:
                issues.append(f"Transactions with null customer_id: {null_customers}")
        
        if issues:
            print("⚠️  Data validation issues found:")
            for issue in issues:
                print(f"   - {issue}")
            return False
        else:
            print("✓ Data validation passed!")
            return True


if __name__ == "__main__":
    # Test data loading
    loader = DataLoader()
    loader.load_all_data()
    loader.preprocess_data()
    loader.validate_data()
    
    summary = loader.get_data_summary()
    print("\n" + "="*60)
    print("DATA SUMMARY")
    print("="*60)
    for key, value in summary.items():
        print(f"{key}: {value}")

