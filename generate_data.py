import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

def generate_sales_data(num_records=250, issue_rate=0.05):
    """Generate synthetic sales data with some intentional quality issues"""
    
    # Set random seed for reproducibility
    np.random.seed(42)
    random.seed(42)
    
    # Product catalog
    products = [
        {'product_id': 'P100', 'name': 'Laptop', 'category': 'Electronics', 'price': 999.99},
        {'product_id': 'P101', 'name': 'Smartphone', 'category': 'Electronics', 'price': 699.99},
        {'product_id': 'P102', 'name': 'Headphones', 'category': 'Electronics', 'price': 149.99},
        {'product_id': 'P200', 'name': 'T-Shirt', 'category': 'Apparel', 'price': 19.99},
        {'product_id': 'P201', 'name': 'Jeans', 'category': 'Apparel', 'price': 49.99},
        {'product_id': 'P300', 'name': 'Coffee Maker', 'category': 'Home', 'price': 79.99},
    ]
    
    # Store locations
    stores = ['NYC', 'LA', 'CHI', 'HOU', 'PHX', 'PHL']
    
    # Generate base data
    data = []
    start_date = datetime(2023, 1, 1)
    
    for i in range(num_records):
        # Random product
        product = random.choice(products)
        
        # Base record - all good
        record = {
            'transaction_id': f'TXN{100000 + i}',
            'customer_id': f'CUST{random.randint(1000, 9999)}',
            'store_id': random.choice(stores),
            'product_id': product['product_id'],
            'product_name': product['name'],
            'category': product['category'],
            'unit_price': product['price'],
            'quantity': random.randint(1, 3),
            'discount': round(random.uniform(0, 0.2), 2),
            'transaction_date': (start_date + timedelta(days=random.randint(0, 364))).strftime('%Y-%m-%d'),
            'payment_method': random.choice(['Credit', 'Debit', 'Cash', 'Gift Card']),
            'return_flag': False
        }
        
        # Calculate total amount
        record['total_amount'] = round(record['unit_price'] * record['quantity'] * (1 - record['discount']), 2)
        
        # Introduce some data quality issues
        if random.random() < issue_rate:
            issue_type = random.randint(1, 8)
            
            if issue_type == 1:  # Missing product_id
                record['product_id'] = None
            elif issue_type == 2:  # Negative quantity
                record['quantity'] = -1 * record['quantity']
            elif issue_type == 3:  # Invalid date
                record['transaction_date'] = '2023-13-32'
            elif issue_type == 4:  # Extreme discount
                record['discount'] = round(random.uniform(0.5, 1.5), 2)
            elif issue_type == 5:  # Mismatched product info
                record['product_name'] = 'Unknown'
            elif issue_type == 6:  # Invalid store
                record['store_id'] = 'INVALID'
            elif issue_type == 7:  # Null total amount
                record['total_amount'] = None
            elif issue_type == 8:  # Return without quantity
                record['return_flag'] = True
                record['quantity'] = 0
        
        data.append(record)
    
    return pd.DataFrame(data)

# Generate and save sample data
if __name__ == "__main__":
    print("Generating sample sales data...")
    df = generate_sales_data(num_records=10000, issue_rate=0.1)  # 10% issue rate for testing
    
    # Save to CSV and Parquet
    df.to_csv('sample_sales_data.csv', index=False)
    df.to_parquet('sample_sales_data.parquet', index=False)
    
    print("Sample data generated:")
    print(f"- CSV: sample_sales_data.csv ({len(df)} records)")
    print(f"- Parquet: sample_sales_data.parquet")
    print("\nSample records:")
    print(df.head(3))