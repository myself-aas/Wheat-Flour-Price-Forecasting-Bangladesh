import pandas as pd
import matplotlib.pyplot as plt
import ruptures as rpt
import os

def detect_structural_breaks(df, output_dir='results/figures'):
    """Detect structural breaks using multiple methods (National Level)."""
    print("-> STRUCTURAL BREAK ANALYSIS")
    os.makedirs(output_dir, exist_ok=True)
    
    results = {}
    national_data = df.groupby('dates')['wheat_flour_price'].mean().values
    dates = df.groupby('dates')['wheat_flour_price'].mean().index
    
    # 4 Different algorithms
    algo_pelt = rpt.Pelt(model="rbf", min_size=12, jump=1).fit(national_data)
    pelt_breaks = algo_pelt.predict(pen=10)
    
    algo_binseg = rpt.Binseg(model="l2", min_size=12, jump=1).fit(national_data)
    binseg_breaks = algo_binseg.predict(n_bkps=5)
    
    algo_window = rpt.Window(width=40, model="l2", min_size=12, jump=1).fit(national_data)
    window_breaks = algo_window.predict(n_bkps=5)
    
    algo_dynp = rpt.Dynp(model="l2", min_size=12, jump=1).fit(national_data)
    dynp_breaks = algo_dynp.predict(n_bkps=5)
    
    results['national'] = {
        'pelt': pelt_breaks,
        'binseg': binseg_breaks,
        'window': window_breaks,
        'dynp': dynp_breaks
    }
    
    # Compile Summary
    break_summary = []
    for method, bps in results['national'].items():
        break_summary.append({
            'Level': 'National',
            'Method': method.upper(),
            'Number_of_Breaks': len(bps) - 1,
            'Break_Points': [dates[i].strftime('%Y-%m-%d') for i in bps[:-1]]
        })
    
    break_df = pd.DataFrame(break_summary)
    print(break_df)
    
    return results, break_df