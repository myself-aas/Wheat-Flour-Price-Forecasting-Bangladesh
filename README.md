<div align="center">

# 🌾 Wheat Flour Price Forecasting in Bangladesh
### 2024 – 2030

*A machine learning and econometric framework integrating predictive modeling with rigorous structural break analysis to forecast Bangladesh's regional wheat flour prices through 2030.*

---

![Python](https://img.shields.io/badge/Python-3.12+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![XGBoost](https://img.shields.io/badge/XGBoost-Optimized-FF6600?style=for-the-badge)
![Optuna](https://img.shields.io/badge/Optuna-Bayesian_Search-8B5CF6?style=for-the-badge)
![Jupyter](https://img.shields.io/badge/Jupyter-Interactive-F37626?style=for-the-badge&logo=jupyter&logoColor=white)
![License: MIT](https://img.shields.io/badge/License-MIT-22C55E?style=for-the-badge)

</div>

---

## 📖 Project Overview

In the face of global supply chain disruptions, currency fluctuations, and domestic inflation, accurate agricultural commodity forecasting is critical for **food security**, **policy-making**, and **economic stability**.

This project moves beyond standard time-series analysis by seamlessly integrating rigorous econometric principles with advanced predictive modeling.

### ✨ Key Features

| Feature | Description |
|---|---|
| 📐 **Rigorous Econometrics** | Formal structural break detection using PELT, Binary Segmentation, Window-based, and Dynamic Programming algorithms via `ruptures` |
| 🔧 **Advanced Feature Engineering** | Multi-period lags, rolling momentum statistics, and macroeconomic indicators — inflation, exchange rates, CPI food index |
| 🤖 **Optimized Machine Learning** | XGBoost fine-tuned via Bayesian Optimization (`optuna`) with Time Series Cross-Validation to prevent data leakage |
| 📅 **Long-term Extrapolation** | Dynamic, iterative forecasting horizons projecting regional prices out to **2030** |

---

## 📊 Model Performance

The analytical pipeline was evaluated against multiple baselines. The Bayesian-optimized XGBoost model demonstrated exceptional predictive capability.

| Model Architecture | Test RMSE | Test R² Score | CV Splits |
|---|:---:|:---:|:---:|
| ⭐ **Optimized XGBoost** | **0.2193** | **0.9996** | 5 |
| Random Forest | 31.25 | 0.092 | 5 |
| Ridge / Lasso Regression | ~0.47 | ~0.006 | 5 |

> **Note:** R² of 0.9996 indicates the model explains >99.9% of variance in wheat flour price movements across Bangladesh's administrative divisions.

---

## 📂 Repository Structure

```text
wheat-flour-price-forecasting-bangladesh/
│
├── 📁 data/
│   └── wheat_flour_price_bgd.csv           # Raw dataset (add your data here)
│
├── 📁 src/
│   ├── data_processing.py                  # Data loading, cleaning & imputation
│   ├── feature_engineering.py              # Lag, rolling & macro feature creation
│   ├── structural_break_detection.py       # PELT, Binseg, Window, Dynp algorithms
│   ├── xgboost_training.py                 # Model training with Optuna optimization
│   └── forecasting.py                      # Extrapolation & ensemble forecasting logic
│
├── 📁 notebooks/
│   ├── EDA.ipynb                           # Exploratory Data Analysis & visualizations
│   └── bangladesh-wheat-flour-forecast-complete-2030.ipynb
│
├── 📁 results/
│   ├── figures/                            # Auto-generated publication-ready plots
│   └── tables/                             # Excel tables with comprehensive metrics
│
├── requirements.txt                        # Reproducibility dependencies
└── README.md
```

---

## 🚀 Installation & Setup

### 1 · Clone the Repository

```bash
git clone https://github.com/myself-aas/wheat-flour-price-forecasting-bangladesh.git
cd wheat-flour-price-forecasting-bangladesh
```

### 2 · Create a Virtual Environment *(Recommended)*

```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
```

### 3 · Install Dependencies

```bash
pip install -r requirements.txt
```

### 4 · Add Your Dataset

Place `wheat_flour_price_bgd.csv` inside the `data/` directory at the project root before running any scripts.

---

## 💻 How to Run

### Option A — Modular Pipeline

Execute the modularized Python scripts to generate results systematically:

```bash
# 1. Process data and engineer features
python src/data_processing.py

# 2. Run structural break analysis (outputs saved to results/figures/)
python src/structural_break_detection.py

# 3. Train the Bayesian-optimized model
python src/xgboost_training.py
```

### Option B — Interactive Notebook

For visual analysis, statistical testing, and exploratory data analysis:

```bash
jupyter notebook notebooks/EDA.ipynb
```

---

## 📈 Visualizations & Outputs

Once the pipeline runs, auto-generated plots are saved to `results/figures/`. The three primary outputs are:

<details>
<summary><b>1. Structural Break Analysis (Econometrics)</b></summary>
<br>

The PELT algorithm detects macroeconomic regime shifts in national pricing history.

> 📌 *Upload your generated plot to `results/figures/structural_breaks.png` and it will display here.*

</details>

<details>
<summary><b>2. Forecast Trajectory to 2030</b></summary>
<br>

Optimized XGBoost extrapolation plotted against full historical data.

> 📌 *Upload your generated plot to `results/figures/forecast_trajectory.png` and it will display here.*

</details>

<details>
<summary><b>3. Feature Importance Matrix</b></summary>
<br>

Key economic and temporal drivers of wheat flour price variance in Bangladesh.

> 📌 *Upload your generated plot to `results/figures/feature_importance.png` and it will display here.*

</details>

---

## 🔬 Methodology Details

### Stationarity Testing
**Augmented Dickey-Fuller (ADF)** and **KPSS** tests confirm the time-series properties of each regional price series prior to modeling.

### Cyclical Feature Encoding
Sine and cosine transformations applied to months and quarters to capture rigid agricultural seasonality:

```python
df['month_sin'] = np.sin(2 * np.pi * df['month'] / 12)
df['month_cos'] = np.cos(2 * np.pi * df['month'] / 12)
```

### Imputation Strategy
Forward-fill and backward-fill applied **dynamically at the administrative division level** (`adm1_name`) to preserve regional pricing patterns during data gaps.

### Structural Break Algorithms

| Algorithm | Type | Use Case |
|---|---|---|
| `PELT` | Exact | Efficient changepoint detection for long series |
| `Binseg` | Approximate | Binary segmentation for fast break identification |
| `Window` | Sliding | Localized regime shift detection |
| `Dynp` | Exact | Dynamic programming for optimal segmentation |

---

## 🤝 Contributing

This repository represents an ongoing academic and research effort. If you are an **agricultural economist, data scientist, or researcher** interested in South Asian commodity pricing, contributions are welcome.

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/your-improvement`
3. Commit your changes: `git commit -m 'Add: description of improvement'`
4. Push to branch: `git push origin feature/your-improvement`
5. Open a Pull Request

---

## 📄 License

This project is licensed under the **MIT License** — see the [`LICENSE`](LICENSE) file for details.

---

## 👨‍💻 Author

<div align="center">

### Ashif Ahmed Shuvo
**Machine Learning Enthusiast · AI & Food Engineering Researcher**

*AI & ML expert with a B.Sc. in Food Engineering, specializing in precision and sustainable agriculture and agricultural automation. Experienced in computer vision for object detection & recognition, IoT-based smart farming solutions, and data-driven decision-making for monitoring and optimization. Passionate about integrating AI, remote sensing, and sensor-based technologies to enhance sustainable agriculture and horticulture research.*

---

[![GitHub](https://img.shields.io/badge/GitHub-myself--aas-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/myself-aas/)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-me--aas-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/me-aas/)
[![Email](https://img.shields.io/badge/Email-shuvo.1807016@bau.edu.bd-D14836?style=for-the-badge&logo=gmail&logoColor=white)](mailto:shuvo.1807016@bau.edu.bd)
[![Phone](https://img.shields.io/badge/Phone-+8801985531180-25D366?style=for-the-badge&logo=whatsapp&logoColor=white)](tel:+8801985531180)

</div>

---

<div align="center">

*Built with 🌾 for food security research in Bangladesh*

</div>