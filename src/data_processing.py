import pandas as pd
import numpy as np

def load_and_prepare_data(filepath='data/wheat_flour_price_bgd.csv'):
    """Load, prepare, and impute the wheat flour price dataset."""
    print("-> LOADING AND PREPARING DATA")
    
    df = pd.read_csv(filepath)
    df['dates'] = pd.to_datetime(df['dates'])
    df = df.sort_values('dates')
    
    # Create time features
    df['year_month'] = df['dates'].dt.to_period('M')
    df['quarter'] = df['dates'].dt.quarter
    df['day_of_year'] = df['dates'].dt.dayofyear
    df['week_of_year'] = df['dates'].dt.isocalendar().week
    
    # Handle missing values via forward/backward fill per division
    numeric_cols = df.select_dtypes(include=[np.number]).columns
    for col in numeric_cols:
        if df[col].isnull().sum() > 0:
            df[col] = df.groupby('adm1_name')[col].transform(lambda x: x.fillna(method='ffill').fillna(method='bfill'))
            
    print(f"Data preparation complete! Final shape: {df.shape}")
    return df

if __name__ == "__main__":
    df = load_and_prepare_data()