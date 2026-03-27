import pandas as pd
import numpy as np

def create_features(df, target_col='wheat_flour_price'):
    """Create comprehensive time-series, lag, and macroeconomic features."""
    print("-> ENGINEERING FEATURES")
    
    df = df.copy()
    df = df.sort_values(['adm1_name', 'dates'])
    
    # Lag features
    for lag in [1, 3, 6, 12]:
        df[f'price_lag_{lag}'] = df.groupby('adm1_name')[target_col].shift(lag)
    
    # Rolling statistics
    for window in [3, 6, 12]:
        df[f'price_rolling_mean_{window}'] = df.groupby('adm1_name')[target_col].transform(
            lambda x: x.rolling(window=window, min_periods=1).mean()
        )
        df[f'price_rolling_std_{window}'] = df.groupby('adm1_name')[target_col].transform(
            lambda x: x.rolling(window=window, min_periods=1).std()
        )
        df[f'price_rolling_min_{window}'] = df.groupby('adm1_name')[target_col].transform(
            lambda x: x.rolling(window=window, min_periods=1).min()
        )
        df[f'price_rolling_max_{window}'] = df.groupby('adm1_name')[target_col].transform(
            lambda x: x.rolling(window=window, min_periods=1).max()
        )
    
    # Exponential moving averages
    for span in [3, 6, 12]:
        df[f'price_ema_{span}'] = df.groupby('adm1_name')[target_col].transform(
            lambda x: x.ewm(span=span, adjust=False).mean()
        )
    
    # Rate of change & Momentum
    for period in [1, 3, 6]:
        df[f'price_roc_{period}'] = df.groupby('adm1_name')[target_col].pct_change(periods=period)
    
    df['price_momentum_3'] = df.groupby('adm1_name')[target_col].diff(3)
    df['price_momentum_6'] = df.groupby('adm1_name')[target_col].diff(6)
    
    # Seasonal decomposition features
    df['month_sin'] = np.sin(2 * np.pi * df['month'] / 12)
    df['month_cos'] = np.cos(2 * np.pi * df['month'] / 12)
    df['quarter_sin'] = np.sin(2 * np.pi * df['quarter'] / 4)
    df['quarter_cos'] = np.cos(2 * np.pi * df['quarter'] / 4)
    
    # Macroeconomic features
    if 'inflation_wheat_flour' in df.columns:
        df['inflation_lag_1'] = df.groupby('adm1_name')['inflation_wheat_flour'].shift(1)
        df['price_x_inflation'] = df[target_col] * df['inflation_wheat_flour'].fillna(0)
        
    if 'international_wheat_price_usd' in df.columns:
        df['intl_price_lag_1'] = df.groupby('adm1_name')['international_wheat_price_usd'].shift(1)
        df['intl_domestic_ratio'] = df['international_wheat_price_usd'] / (df[target_col] + 1e-8)
        
    if 'exchange_rate_unofficial' in df.columns:
        df['exchange_rate_lag_1'] = df.groupby('adm1_name')['exchange_rate_unofficial'].shift(1)
        df['price_x_exchange'] = df[target_col] * df['exchange_rate_unofficial'].fillna(0)

    # Division encoding
    for div in sorted(df['adm1_name'].dropna().unique()):
        df[f'division_{div}'] = (df['adm1_name'] == div).astype(int)
    
    return df