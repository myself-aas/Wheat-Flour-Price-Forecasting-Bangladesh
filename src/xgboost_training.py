import pandas as pd
import numpy as np
import xgboost as xgb
from sklearn.model_selection import TimeSeriesSplit
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score, mean_absolute_percentage_error
import optuna

def train_xgboost_model(df, target_col='wheat_flour_price', test_size=0.2):
    """Train XGBoost model with Bayesian Optimization using Optuna."""
    print("-> TRAINING XGBOOST MODEL WITH BAYESIAN OPTIMIZATION")
    
    # Identify feature columns
    drop_cols = ['dates', 'adm1_name', 'adm2_name', 'mkt_name', 'year_month', target_col, 'eo_id', 'lat', 'lon']
    feature_cols = [col for col in df.columns if col not in drop_cols]
    
    df_model = df[feature_cols + [target_col]].dropna()
    X = df_model[feature_cols]
    y = df_model[target_col]
    
    split_idx = int(len(df_model) * (1 - test_size))
    X_train, X_test = X[:split_idx], X[split_idx:]
    y_train, y_test = y[:split_idx], y[split_idx:]
    
    def objective(trial):
        param = {
            'objective': 'reg:squarederror',
            'random_state': 42,
            'learning_rate': trial.suggest_float('learning_rate', 0.01, 0.3, log=True),
            'max_depth': trial.suggest_int('max_depth', 3, 12),
            'n_estimators': trial.suggest_int('n_estimators', 100, 1000),
            'subsample': trial.suggest_float('subsample', 0.6, 1.0),
            'colsample_bytree': trial.suggest_float('colsample_bytree', 0.6, 1.0)
        }
        
        tscv = TimeSeriesSplit(n_splits=5)
        scores = []
        for train_idx, val_idx in tscv.split(X_train):
            model = xgb.XGBRegressor(**param)
            model.fit(X_train.iloc[train_idx], y_train.iloc[train_idx])
            preds = model.predict(X_train.iloc[val_idx])
            scores.append(np.sqrt(mean_squared_error(y_train.iloc[val_idx], preds)))
        return np.mean(scores)
    
    study = optuna.create_study(direction='minimize', sampler=optuna.samplers.TPESampler())
    study.optimize(objective, n_trials=30, timeout=600)
    
    best_model = xgb.XGBRegressor(**study.best_params, random_state=42)
    best_model.fit(X_train, y_train)
    
    # Validation
    preds = best_model.predict(X_test)
    metrics = {
        'RMSE': np.sqrt(mean_squared_error(y_test, preds)),
        'MAPE': mean_absolute_percentage_error(y_test, preds) * 100,
        'R2': r2_score(y_test, preds)
    }
    print(f"Test Metrics: {metrics}")
    
    return best_model, feature_cols, study.best_params