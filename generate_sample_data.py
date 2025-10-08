"""
Sample script to generate test Parquet files for the visualizer application.
Run this script to create sample data files for testing the application.
"""

import pandas as pd
import numpy as np
import pyarrow as pa
import pyarrow.parquet as pq
from datetime import datetime, timedelta

def create_sample_sales_data(num_rows=10000):
    """Create a sample sales dataset."""
    np.random.seed(42)
    
    # Generate sample data
    data = {
        'order_id': range(1, num_rows + 1),
        'customer_id': np.random.randint(1000, 9999, num_rows),
        'product_name': np.random.choice([
            'Laptop', 'Mouse', 'Keyboard', 'Monitor', 'Headphones',
            'Webcam', 'Microphone', 'USB Cable', 'HDMI Cable', 'Desk Mat'
        ], num_rows),
        'category': np.random.choice(['Electronics', 'Accessories', 'Cables'], num_rows),
        'quantity': np.random.randint(1, 10, num_rows),
        'unit_price': np.round(np.random.uniform(10, 1000, num_rows), 2),
        'discount': np.round(np.random.uniform(0, 0.3, num_rows), 2),
        'order_date': [
            datetime(2024, 1, 1) + timedelta(days=int(x))
            for x in np.random.randint(0, 365, num_rows)
        ],
        'region': np.random.choice(['North', 'South', 'East', 'West'], num_rows),
        'status': np.random.choice(['Completed', 'Pending', 'Cancelled'], num_rows, p=[0.7, 0.2, 0.1]),
    }
    
    df = pd.DataFrame(data)
    
    # Calculate total price
    df['total_price'] = df['quantity'] * df['unit_price'] * (1 - df['discount'])
    
    # Add some null values for testing
    null_indices = np.random.choice(df.index, size=int(num_rows * 0.05), replace=False)
    df.loc[null_indices, 'discount'] = None
    
    return df


def create_sample_employee_data(num_rows=1000):
    """Create a sample employee dataset."""
    np.random.seed(123)
    
    departments = ['Engineering', 'Sales', 'Marketing', 'HR', 'Finance', 'Operations']
    positions = ['Junior', 'Senior', 'Lead', 'Manager', 'Director']
    
    data = {
        'employee_id': range(1, num_rows + 1),
        'first_name': np.random.choice([
            'John', 'Jane', 'Michael', 'Emily', 'David', 'Sarah',
            'Robert', 'Lisa', 'James', 'Mary'
        ], num_rows),
        'last_name': np.random.choice([
            'Smith', 'Johnson', 'Williams', 'Brown', 'Jones',
            'Garcia', 'Miller', 'Davis', 'Rodriguez', 'Martinez'
        ], num_rows),
        'department': np.random.choice(departments, num_rows),
        'position': np.random.choice(positions, num_rows),
        'salary': np.random.randint(40000, 150000, num_rows),
        'hire_date': [
            datetime(2015, 1, 1) + timedelta(days=int(x))
            for x in np.random.randint(0, 3650, num_rows)
        ],
        'years_experience': np.random.randint(0, 20, num_rows),
        'performance_score': np.round(np.random.uniform(1.0, 5.0, num_rows), 1),
        'is_remote': np.random.choice([True, False], num_rows, p=[0.4, 0.6]),
    }
    
    df = pd.DataFrame(data)
    
    # Add email
    df['email'] = (df['first_name'] + '.' + df['last_name'] + '@company.com').str.lower()
    
    # Add some null values
    null_indices = np.random.choice(df.index, size=int(num_rows * 0.03), replace=False)
    df.loc[null_indices, 'performance_score'] = None
    
    return df


def create_sample_iot_data(num_rows=50000):
    """Create a sample IoT sensor dataset."""
    np.random.seed(456)
    
    num_sensors = 100
    
    data = {
        'timestamp': [
            datetime(2024, 1, 1) + timedelta(minutes=int(x))
            for x in range(num_rows)
        ],
        'sensor_id': np.random.randint(1, num_sensors, num_rows),
        'temperature': np.round(np.random.normal(22, 5, num_rows), 2),
        'humidity': np.round(np.random.uniform(30, 80, num_rows), 2),
        'pressure': np.round(np.random.normal(1013, 10, num_rows), 2),
        'battery_level': np.round(np.random.uniform(0, 100, num_rows), 1),
        'signal_strength': np.random.randint(-90, -20, num_rows),
        'status': np.random.choice(['active', 'idle', 'error'], num_rows, p=[0.8, 0.15, 0.05]),
    }
    
    df = pd.DataFrame(data)
    
    # Add location
    df['location'] = 'Zone_' + (df['sensor_id'] % 10).astype(str)
    
    # Add some null values for error states
    error_indices = df[df['status'] == 'error'].index
    if len(error_indices) > 0:
        df.loc[error_indices, 'temperature'] = None
    
    return df


def save_parquet_files():
    """Generate and save all sample parquet files."""
    print("Generating sample Parquet files...")
    
    # Create sales data
    print("Creating sales data...")
    sales_df = create_sample_sales_data(10000)
    sales_df.to_parquet('sample_sales_data.parquet', engine='pyarrow', compression='snappy')
    print(f"✅ Created sample_sales_data.parquet ({len(sales_df)} rows, {len(sales_df.columns)} columns)")
    
    # Create employee data
    print("Creating employee data...")
    employee_df = create_sample_employee_data(1000)
    employee_df.to_parquet('sample_employee_data.parquet', engine='pyarrow', compression='snappy')
    print(f"✅ Created sample_employee_data.parquet ({len(employee_df)} rows, {len(employee_df.columns)} columns)")
    
    # Create IoT data
    print("Creating IoT sensor data...")
    iot_df = create_sample_iot_data(50000)
    iot_df.to_parquet('sample_iot_data.parquet', engine='pyarrow', compression='snappy')
    print(f"✅ Created sample_iot_data.parquet ({len(iot_df)} rows, {len(iot_df.columns)} columns)")
    
    print("\n✨ All sample files created successfully!")
    print("\nYou can now test the Parquet Visualizer with these files:")
    print("  - sample_sales_data.parquet")
    print("  - sample_employee_data.parquet")
    print("  - sample_iot_data.parquet")


if __name__ == "__main__":
    save_parquet_files()
