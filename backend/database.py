"""
Database Management Module
===========================
Handles SQLite database operations for storing and querying grocery mart data.
"""

import sqlite3
import pandas as pd
from pathlib import Path
from typing import Optional, List, Dict
import json


class GroceryMartDB:
    """SQLite database manager for Grocery Mart system."""
    
    def __init__(self, db_path='grocery_mart.db'):
        """
        Initialize database connection.
        
        Args:
            db_path (str): Path to SQLite database file
        """
        self.db_path = db_path
        self.conn = None
        self._connect()
        self._create_tables()
    
    def _connect(self):
        """Establish database connection."""
        self.conn = sqlite3.connect(self.db_path, check_same_thread=False)
        self.conn.row_factory = sqlite3.Row  # Enable column access by name
    
    def get_connection(self):
        """Get a new database connection for thread-safe operations."""
        conn = sqlite3.connect(self.db_path, check_same_thread=False)
        conn.row_factory = sqlite3.Row
        return conn
    
    def _create_tables(self):
        """Create database tables if they don't exist."""
        cursor = self.conn.cursor()
        
        # Products table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS products (
                product_id INTEGER PRIMARY KEY,
                category TEXT,
                subcategory TEXT,
                product_name TEXT,
                brand TEXT,
                mrp_npr REAL,
                cost_price_npr REAL,
                margin_percent REAL,
                demand_level TEXT,
                perishable INTEGER,
                shelf_life_days INTEGER,
                unit_type TEXT,
                local_product INTEGER
            )
        ''')
        
        # Customers table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS customers (
                customer_id INTEGER PRIMARY KEY,
                area TEXT,
                age_group TEXT,
                family_size INTEGER,
                income_level TEXT,
                visit_frequency TEXT,
                avg_basket_size_npr REAL,
                price_sensitive INTEGER,
                organic_preference INTEGER,
                local_product_preference INTEGER,
                payment_preference TEXT,
                loyalty_member INTEGER,
                months_shopping INTEGER,
                customer_since TEXT,
                total_spent REAL,
                avg_basket REAL,
                visit_count INTEGER,
                customer_lifetime_value REAL
            )
        ''')
        
        # Transactions table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS transactions (
                transaction_id INTEGER PRIMARY KEY,
                customer_id INTEGER,
                transaction_date TEXT,
                transaction_time TEXT,
                day_of_week TEXT,
                hour INTEGER,
                time_of_day TEXT,
                num_items INTEGER,
                total_amount REAL,
                payment_method TEXT,
                loyalty_points_earned INTEGER,
                is_festival_season INTEGER,
                year INTEGER,
                month INTEGER,
                day INTEGER,
                weekday INTEGER,
                is_weekend INTEGER,
                is_peak_hour INTEGER,
                FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
            )
        ''')
        
        # Transaction items table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS transaction_items (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                transaction_id INTEGER,
                product_id INTEGER,
                quantity REAL,
                unit_price REAL,
                discount_percent REAL,
                item_total REAL,
                product_name TEXT,
                category TEXT,
                subcategory TEXT,
                perishable INTEGER,
                local_product INTEGER,
                FOREIGN KEY (transaction_id) REFERENCES transactions(transaction_id),
                FOREIGN KEY (product_id) REFERENCES products(product_id)
            )
        ''')
        
        # Product performance table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS product_performance (
                product_id INTEGER PRIMARY KEY,
                total_quantity_sold REAL,
                total_revenue REAL,
                transaction_count INTEGER,
                product_name TEXT,
                category TEXT,
                cost_price_npr REAL,
                margin_percent REAL,
                total_cost REAL,
                total_profit REAL,
                profit_margin REAL,
                FOREIGN KEY (product_id) REFERENCES products(product_id)
            )
        ''')
        
        # Create indexes for better query performance
        cursor.execute('CREATE INDEX IF NOT EXISTS idx_transactions_customer ON transactions(customer_id)')
        cursor.execute('CREATE INDEX IF NOT EXISTS idx_transactions_date ON transactions(transaction_date)')
        cursor.execute('CREATE INDEX IF NOT EXISTS idx_items_transaction ON transaction_items(transaction_id)')
        cursor.execute('CREATE INDEX IF NOT EXISTS idx_items_product ON transaction_items(product_id)')
        
        self.conn.commit()
    
    def load_data_from_dataframes(self, loader):
        """
        Load data from DataLoader into database.
        
        Args:
            loader: DataLoader instance with loaded data
        """
        print("\nLoading data into database...")
        cursor = self.conn.cursor()
        
        # Clear existing data
        cursor.execute('DELETE FROM transaction_items')
        cursor.execute('DELETE FROM transactions')
        cursor.execute('DELETE FROM product_performance')
        cursor.execute('DELETE FROM customers')
        cursor.execute('DELETE FROM products')
        
        # Load products
        if loader.products is not None:
            loader.products.to_sql('products', self.conn, if_exists='append', index=False)
            print(f"✓ Loaded {len(loader.products)} products")
        
        # Load customers
        if loader.customers is not None:
            # Select only columns that exist in both dataframe and table
            customer_cols = ['customer_id', 'area', 'age_group', 'family_size', 'income_level',
                           'visit_frequency', 'avg_basket_size_npr', 'price_sensitive',
                           'organic_preference', 'local_product_preference', 'payment_preference',
                           'loyalty_member', 'months_shopping', 'customer_since']
            
            # Add computed columns if they exist
            for col in ['total_spent', 'avg_basket', 'visit_count', 'customer_lifetime_value']:
                if col in loader.customers.columns:
                    customer_cols.append(col)
            
            loader.customers[customer_cols].to_sql('customers', self.conn, if_exists='append', index=False)
            print(f"✓ Loaded {len(loader.customers)} customers")
        
        # Load transactions
        if loader.transactions is not None:
            loader.transactions.to_sql('transactions', self.conn, if_exists='append', index=False)
            print(f"✓ Loaded {len(loader.transactions):,} transactions")
        
        # Load transaction items
        if loader.transaction_items is not None:
            loader.transaction_items.to_sql('transaction_items', self.conn, if_exists='append', index=False)
            print(f"✓ Loaded {len(loader.transaction_items):,} transaction items")
        
        # Load product performance
        if loader.product_performance is not None:
            loader.product_performance.to_sql('product_performance', self.conn, if_exists='append', index=False)
            print(f"✓ Loaded {len(loader.product_performance)} product performance records")
        
        self.conn.commit()
        print("✓ Database loading complete!")
    
    def execute_query(self, query: str, params: tuple = None) -> List[Dict]:
        """
        Execute SQL query and return results as list of dictionaries.
        
        Args:
            query (str): SQL query string
            params (tuple): Query parameters
        
        Returns:
            List of dictionaries representing rows
        """
        conn = self.get_connection()
        try:
            cursor = conn.cursor()
            if params:
                cursor.execute(query, params)
            else:
                cursor.execute(query)
            
            columns = [desc[0] for desc in cursor.description]
            results = [dict(zip(columns, row)) for row in cursor.fetchall()]
            return results
        finally:
            conn.close()
    
    def get_revenue_by_category(self) -> pd.DataFrame:
        """Get revenue breakdown by product category."""
        query = '''
            SELECT 
                p.category,
                COUNT(DISTINCT ti.transaction_id) as transaction_count,
                SUM(ti.item_total) as total_revenue,
                SUM(ti.quantity) as total_quantity
            FROM transaction_items ti
            JOIN products p ON ti.product_id = p.product_id
            GROUP BY p.category
            ORDER BY total_revenue DESC
        '''
        conn = self.get_connection()
        try:
            return pd.read_sql_query(query, conn)
        finally:
            conn.close()
    
    def get_customer_segments(self) -> pd.DataFrame:
        """Get customer segmentation analysis."""
        query = '''
            SELECT 
                income_level,
                COUNT(*) as customer_count,
                AVG(total_spent) as avg_lifetime_value,
                AVG(avg_basket) as avg_basket_size,
                AVG(visit_count) as avg_visits,
                SUM(CASE WHEN loyalty_member = 1 THEN 1 ELSE 0 END) as loyalty_members
            FROM customers
            WHERE total_spent IS NOT NULL
            GROUP BY income_level
            ORDER BY avg_lifetime_value DESC
        '''
        conn = self.get_connection()
        try:
            return pd.read_sql_query(query, conn)
        finally:
            conn.close()
    
    def get_top_products(self, limit=10, by='revenue') -> pd.DataFrame:
        """
        Get top products by revenue, profit, or quantity.
        
        Args:
            limit (int): Number of products to return
            by (str): 'revenue', 'profit', or 'quantity'
        """
        if by == 'quantity':
            order_by = 'total_quantity_sold DESC'
        elif by == 'profit':
            order_by = 'total_profit DESC'
        else:
            order_by = 'total_revenue DESC'
        
        query = f'''
            SELECT 
                product_name,
                category,
                total_revenue,
                total_profit,
                profit_margin,
                transaction_count,
                total_quantity_sold
            FROM product_performance
            ORDER BY {order_by}
            LIMIT {limit}
        '''
        conn = self.get_connection()
        try:
            return pd.read_sql_query(query, conn)
        finally:
            conn.close()
    
    def get_hourly_traffic(self) -> pd.DataFrame:
        """Get hourly transaction patterns."""
        query = '''
            SELECT 
                hour,
                COUNT(*) as transaction_count,
                AVG(total_amount) as avg_basket,
                SUM(total_amount) as total_revenue
            FROM transactions
            GROUP BY hour
            ORDER BY hour
        '''
        conn = self.get_connection()
        try:
            return pd.read_sql_query(query, conn)
        finally:
            conn.close()
    
    def get_day_of_week_patterns(self) -> pd.DataFrame:
        """Get day of week shopping patterns."""
        query = '''
            SELECT 
                day_of_week,
                COUNT(*) as transaction_count,
                AVG(total_amount) as avg_basket,
                SUM(total_amount) as total_revenue
            FROM transactions
            GROUP BY day_of_week
            ORDER BY 
                CASE day_of_week
                    WHEN 'Monday' THEN 1
                    WHEN 'Tuesday' THEN 2
                    WHEN 'Wednesday' THEN 3
                    WHEN 'Thursday' THEN 4
                    WHEN 'Friday' THEN 5
                    WHEN 'Saturday' THEN 6
                    WHEN 'Sunday' THEN 7
                END
        '''
        conn = self.get_connection()
        try:
            return pd.read_sql_query(query, conn)
        finally:
            conn.close()
    
    def close(self):
        """Close database connection."""
        if self.conn:
            self.conn.close()

