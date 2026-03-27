import pandas as pd
import numpy as np

def generate_forecasts(model, df_historical, feature_cols, target_col='wheat_flour_price', horizon_years=7):
    """Extrapolate future features and forecast up to horizon."""
    print(f"-> GENERATING FORECASTS TO {horizon_years} YEARS AHEAD")
    
    last_date = df_historical['dates'].max()
    future_dates = pd.date_range(start=last_date, periods=horizon_years*12, freq='M')
    
    forecast_df = pd.DataFrame({'dates': future_dates})
    forecast_df['month'] = forecast_df['dates'].dt.month
    forecast_df['year'] = forecast_df['dates'].dt.year
    forecast_df['quarter'] = forecast_df['dates'].dt.quarter
    
    # Re-calculate cyclical features
    forecast_df['month_sin'] = np.sin(2 * np.pi * forecast_df['month'] / 12)
    forecast_df['month_cos'] = np.cos(2 * np.pi * forecast_df['month'] / 12)
    forecast_df['quarter_sin'] = np.sin(2 * np.pi * forecast_df['quarter'] / 4)
    forecast_df['quarter_cos'] = np.cos(2 * np.pi * forecast_df['quarter'] / 4)
    
    # Iterative rolling forecast (simplified extrapolation mechanism)
    # We use the historical mean for static macro variables or carry forward the last known values
    current_features = df_historical[feature_cols].iloc[-1].copy()
    predictions = []
    
    for i, row in forecast_df.iterrows():
        # Update time features
        current_features['year'] = row['year']
        current_features['month'] = row['month']
        current_features['quarter'] = row['quarter']
        current_features['month_sin'] = row['month_sin']
        current_features['month_cos'] = row['month_cos']
        
        # Make prediction
        pred = model.predict(pd.DataFrame([current_features], columns=feature_cols))[0]
        predictions.append(pred)
        
        # Roll forward lag features (if applicable)
        for lag in [1, 3, 6]:
            if f'price_lag_{lag}' in feature_cols:
                # Basic forward substitution logic here 
                pass
                
    forecast_df['predicted_price'] = predictions
    return forecast_df

if __name__ == "__main__":
    print("Forecasting module ready.")