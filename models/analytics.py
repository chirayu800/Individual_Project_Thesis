"""
Analytics and Business Intelligence Module
===========================================
Provides advanced analytics for sales optimization, customer segmentation,
and profit maximization.
"""

import pandas as pd
import numpy as np
from collections import Counter
from itertools import combinations
from typing import Dict, List, Tuple
import warnings
warnings.filterwarnings('ignore')


class GroceryMartAnalytics:
    """Advanced analytics engine for grocery mart optimization."""
    
    def __init__(self, db):
        """
        Initialize analytics engine.
        
        Args:
            db: GroceryMartDB instance
        """
        self.db = db
    
    def calculate_customer_lifetime_value(self) -> pd.DataFrame:
        """
        Calculate Customer Lifetime Value (CLV) for all customers.
        
        Returns:
            DataFrame with CLV metrics
        """
        query = '''
            SELECT 
                c.customer_id,
                c.income_level,
                c.visit_frequency,
                c.total_spent,
                c.visit_count,
                c.months_shopping,
                CASE 
                    WHEN c.months_shopping > 0 THEN c.total_spent / c.months_shopping
                    ELSE 0
                END as monthly_value,
                CASE 
                    WHEN c.months_shopping > 0 THEN (c.total_spent / c.months_shopping) * 12
                    ELSE 0
                END as clv_12months
            FROM customers c
            WHERE c.total_spent IS NOT NULL
            ORDER BY clv_12months DESC
        '''
        conn = self.db.get_connection()
        try:
            return pd.read_sql_query(query, conn)
        finally:
            conn.close()
    
    def segment_customers(self) -> Dict[str, pd.DataFrame]:
        """
        Perform RFM (Recency, Frequency, Monetary) customer segmentation.
        
        Returns:
            Dictionary with segment dataframes
        """
        query = '''
            SELECT 
                c.customer_id,
                c.total_spent as monetary,
                c.visit_count as frequency,
                MAX(t.transaction_date) as last_transaction_date,
                c.income_level,
                c.loyalty_member
            FROM customers c
            LEFT JOIN transactions t ON c.customer_id = t.customer_id
            WHERE c.total_spent IS NOT NULL
            GROUP BY c.customer_id
        '''
        conn = self.db.get_connection()
        try:
            df = pd.read_sql_query(query, conn)
        finally:
            conn.close()
        
        if len(df) == 0:
            return {}
        
        # Calculate recency (days since last transaction)
        df['last_transaction_date'] = pd.to_datetime(df['last_transaction_date'])
        df['recency_days'] = (pd.Timestamp.now() - df['last_transaction_date']).dt.days
        
        # Helper function to safely create quantile scores
        def safe_qcut(series, q=5, reverse=False):
            """Safely create quantile scores using percentile ranking."""
            try:
                # Use percentile ranking which always works
                percentiles = series.rank(pct=True, method='min')
                
                if reverse:
                    # Lower values get higher scores (for recency)
                    # Invert: 1.0 percentile -> score 1, 0.0 percentile -> score 5
                    scores = (1 - percentiles) * (q - 1) + 1
                else:
                    # Higher values get higher scores (for frequency/monetary)
                    # 0.0 percentile -> score 1, 1.0 percentile -> score 5
                    scores = percentiles * (q - 1) + 1
                
                # Round to nearest integer and clip to valid range
                scores = scores.round().astype(int).clip(1, q)
                return pd.Series(scores, index=series.index)
            except Exception:
                # Fallback: return middle score for all
                return pd.Series([3] * len(series), index=series.index)
        
        # Create RFM scores (1-5 scale)
        df['R_score'] = safe_qcut(df['recency_days'], q=5, reverse=True)  # Lower recency = higher score
        df['F_score'] = safe_qcut(df['frequency'], q=5, reverse=False)    # Higher frequency = higher score
        df['M_score'] = safe_qcut(df['monetary'], q=5, reverse=False)    # Higher monetary = higher score
        
        # Ensure scores are integers
        df['R_score'] = df['R_score'].astype(int)
        df['F_score'] = df['F_score'].astype(int)
        df['M_score'] = df['M_score'].astype(int)
        
        df['RFM_score'] = df['R_score'] + df['F_score'] + df['M_score']
        
        # Define segments
        def assign_segment(row):
            r, f, m = row['R_score'], row['F_score'], row['M_score']
            if r >= 4 and f >= 4 and m >= 4:
                return 'Champions'
            elif r >= 3 and f >= 3 and m >= 3:
                return 'Loyal Customers'
            elif r <= 2 and f >= 3 and m >= 3:
                return 'At Risk'
            elif r >= 4 and f <= 2:
                return 'New Customers'
            elif r <= 2 and f <= 2 and m <= 2:
                return 'Lost Customers'
            else:
                return 'Regular Customers'
        
        df['segment'] = df.apply(assign_segment, axis=1)
        
        # Group by segment
        segments = {}
        for segment in df['segment'].unique():
            segments[segment] = df[df['segment'] == segment]
        
        return segments
    
    def market_basket_analysis(self, min_support=0.01, top_n=20) -> List[Tuple]:
        """
        Perform market basket analysis to find frequent product pairs.
        
        Args:
            min_support (float): Minimum support threshold
            top_n (int): Number of top pairs to return
        
        Returns:
            List of tuples (product1, product2, frequency, support)
        """
        query = '''
            SELECT 
                ti.transaction_id,
                ti.product_name,
                ti.category
            FROM transaction_items ti
            WHERE ti.product_name IS NOT NULL
        '''
        conn = self.db.get_connection()
        try:
            df = pd.read_sql_query(query, conn)
        finally:
            conn.close()
        
        # Create baskets (products per transaction)
        baskets = df.groupby('transaction_id')['product_name'].apply(list).values
        
        # Find product pairs
        pairs = []
        for basket in baskets:
            if len(basket) >= 2:
                # Get unique products in basket
                unique_products = sorted(set(basket))
                pairs.extend(list(combinations(unique_products, 2)))
        
        # Count pair frequencies
        pair_counts = Counter(pairs)
        total_transactions = len(baskets)
        
        # Calculate support and filter
        frequent_pairs = []
        for (prod1, prod2), count in pair_counts.most_common(top_n * 2):
            support = count / total_transactions
            if support >= min_support:
                frequent_pairs.append((prod1, prod2, count, support))
        
        return sorted(frequent_pairs, key=lambda x: x[2], reverse=True)[:top_n]
    
    def abc_analysis(self) -> pd.DataFrame:
        """
        Perform ABC analysis on products based on revenue.
        
        Returns:
            DataFrame with ABC classification
        """
        query = '''
            SELECT 
                product_id,
                product_name,
                category,
                total_revenue,
                total_profit,
                transaction_count
            FROM product_performance
            ORDER BY total_revenue DESC
        '''
        conn = self.db.get_connection()
        try:
            df = pd.read_sql_query(query, conn)
        finally:
            conn.close()
        
        if len(df) == 0:
            return pd.DataFrame()
        
        # Calculate cumulative revenue percentage
        df['cumulative_revenue'] = df['total_revenue'].cumsum()
        total_revenue = df['total_revenue'].sum()
        df['revenue_percentage'] = (df['cumulative_revenue'] / total_revenue * 100)
        
        # Classify products
        df['abc_class'] = 'C'
        df.loc[df['revenue_percentage'] <= 80, 'abc_class'] = 'A'
        df.loc[(df['revenue_percentage'] > 80) & (df['revenue_percentage'] <= 95), 'abc_class'] = 'B'
        
        return df
    
    def identify_slow_movers(self, threshold_transactions=500) -> pd.DataFrame:
        """
        Identify slow-moving products that may need discounting.
        
        Args:
            threshold_transactions (int): Transaction count threshold
        
        Returns:
            DataFrame of slow-moving products
        """
        query = '''
            SELECT 
                pp.product_id,
                pp.product_name,
                pp.category,
                pp.transaction_count,
                pp.total_revenue,
                pp.total_profit,
                p.perishable,
                p.shelf_life_days
            FROM product_performance pp
            JOIN products p ON pp.product_id = p.product_id
            WHERE pp.transaction_count < ?
            ORDER BY pp.transaction_count ASC, pp.total_revenue DESC
        '''
        conn = self.db.get_connection()
        try:
            return pd.read_sql_query(query, conn, params=(threshold_transactions,))
        finally:
            conn.close()
    
    def calculate_profitability_metrics(self) -> Dict:
        """
        Calculate overall profitability metrics.
        
        Returns:
            Dictionary with key metrics
        """
        query = '''
            SELECT 
                SUM(total_revenue) as total_revenue,
                SUM(total_profit) as total_profit,
                AVG(profit_margin) as avg_margin,
                COUNT(*) as product_count
            FROM product_performance
        '''
        conn = self.db.get_connection()
        try:
            result = pd.read_sql_query(query, conn)
        finally:
            conn.close()
        
        if len(result) == 0:
            return {}
        
        row = result.iloc[0]
        metrics = {
            'total_revenue': float(row['total_revenue']) if pd.notna(row['total_revenue']) else 0,
            'total_profit': float(row['total_profit']) if pd.notna(row['total_profit']) else 0,
            'avg_margin': float(row['avg_margin']) if pd.notna(row['avg_margin']) else 0,
            'product_count': int(row['product_count']) if pd.notna(row['product_count']) else 0
        }
        
        if metrics['total_revenue'] > 0:
            metrics['overall_margin'] = (metrics['total_profit'] / metrics['total_revenue']) * 100
        else:
            metrics['overall_margin'] = 0
        
        return metrics
    
    def get_category_performance(self) -> pd.DataFrame:
        """
        Analyze performance by product category.
        
        Returns:
            DataFrame with category metrics
        """
        query = '''
            SELECT 
                p.category,
                COUNT(DISTINCT pp.product_id) as product_count,
                SUM(pp.total_revenue) as total_revenue,
                SUM(pp.total_profit) as total_profit,
                AVG(pp.profit_margin) as avg_margin,
                SUM(pp.transaction_count) as total_transactions
            FROM product_performance pp
            JOIN products p ON pp.product_id = p.product_id
            GROUP BY p.category
            ORDER BY total_revenue DESC
        '''
        conn = self.db.get_connection()
        try:
            df = pd.read_sql_query(query, conn)
        finally:
            conn.close()
        
        if len(df) > 0:
            df['margin_percentage'] = (df['total_profit'] / df['total_revenue'] * 100).round(2)
        
        return df
    
    def get_seasonal_trends(self) -> pd.DataFrame:
        """
        Analyze seasonal/monthly trends.
        
        Returns:
            DataFrame with monthly trends
        """
        query = '''
            SELECT 
                month,
                COUNT(*) as transaction_count,
                SUM(total_amount) as total_revenue,
                AVG(total_amount) as avg_basket,
                COUNT(DISTINCT customer_id) as unique_customers
            FROM transactions
            GROUP BY month
            ORDER BY month
        '''
        conn = self.db.get_connection()
        try:
            return pd.read_sql_query(query, conn)
        finally:
            conn.close()
    
    def generate_recommendations(self) -> List[Dict]:
        """
        Generate actionable business recommendations.
        
        Returns:
            List of recommendation dictionaries
        """
        recommendations = []
        
        # Get profitability metrics
        metrics = self.calculate_profitability_metrics()
        
        # Recommendation 1: Margin optimization
        if metrics.get('overall_margin', 0) < 20:
            recommendations.append({
                'priority': 'High',
                'category': 'Pricing',
                'title': 'Improve Overall Profit Margin',
                'description': f"Current margin is {metrics.get('overall_margin', 0):.1f}%. Target: 22%",
                'action': 'Review pricing strategy for low-margin products, consider bundling high-margin items'
            })
        
        # Get slow movers
        slow_movers = self.identify_slow_movers()
        perishable_slow = slow_movers[slow_movers['perishable'] == 1] if 'perishable' in slow_movers.columns else pd.DataFrame()
        
        if len(perishable_slow) > 0:
            recommendations.append({
                'priority': 'High',
                'category': 'Inventory',
                'title': 'Address Slow-Moving Perishables',
                'description': f"{len(perishable_slow)} perishable products are slow-moving",
                'action': 'Implement dynamic pricing/discounts for items near expiry'
            })
        
        # Get top products
        top_products = self.db.get_top_products(limit=5, by='profit')
        if len(top_products) > 0:
            recommendations.append({
                'priority': 'Medium',
                'category': 'Product Placement',
                'title': 'Optimize Shelf Placement',
                'description': 'High-profit products should be at eye level',
                'action': f"Prominently display: {', '.join(top_products['product_name'].head(3).tolist())}"
            })
        
        # Get hourly patterns
        hourly = self.db.get_hourly_traffic()
        if len(hourly) > 0:
            peak_hour = hourly.loc[hourly['transaction_count'].idxmax()]
            recommendations.append({
                'priority': 'Medium',
                'category': 'Operations',
                'title': 'Optimize Peak Hour Staffing',
                'description': f"Peak hour: {int(peak_hour['hour'])}:00 with {int(peak_hour['transaction_count'])} transactions",
                'action': 'Increase staff during peak hours (5-8 PM)'
            })
        
        return recommendations

