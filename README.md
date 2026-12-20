# Smart Student Attendance Forecasting System

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)
![Statsmodels](https://img.shields.io/badge/Statsmodels-SARIMA%20%2F%20HW-0F766E)
![Scikit-learn](https://img.shields.io/badge/scikit--learn-Random%20Forest-F7931E?logo=scikitlearn&logoColor=white)
![Best MAPE](https://img.shields.io/badge/Best%20MAPE-3.45%25-10B981)
![Best R2](https://img.shields.io/badge/Best%20R%C2%B2-0.806-0284C7)

End-to-end time-series predictive analytics pipeline modeling **240 active instructional days** for an M.Sc. (Data Science) cohort under **SPPU 75% minimum attendance compliance** rules. Developed at Dr. D. Y. Patil Arts, Commerce & Science College, Pimpri, Pune.

---

## Verified Benchmark Results (`analysis_summary.json`)

- **Cohort Statistics (`n = 240` days):** Mean **`84.01%`** · Std Dev **`7.51%`** · Median **`83.33%`** · Range **`56.67% – 98.33%`**
- **Stationarity (ADF Test):** Statistic = **`-3.1676`**, **`p = 0.0219`** (`< 0.05` → stationary)

| Model | MAE | RMSE | MAPE | R² |
|---|---:|---:|---:|---:|
| **Random Forest Regressor** *(lag + rolling + calendar + exam/weather)* | **`2.915`** | **`3.694`** | **`3.45%`** | **`0.806`** |
| Seasonal Naive | `6.342` | `8.601` | `7.34%` | `-0.050` |
| SARIMA`(1,0,1)(1,1,1)[6]` | `7.749` | `8.967` | `9.03%` | `-0.141` |
| Holt-Winters Triple Exponential Smoothing | `7.820` | `9.078` | `9.05%` | `-0.169` |

---

## Output Visualizations Gallery

| EDA & Seasonal Decomposition | Day-of-Week Distribution |
|---|---|
| ![EDA and Decomposition](charts/fig1_eda_and_decomposition.png) | ![Day of Week Distribution](charts/fig_day_of_week_distribution.png) |

| ACF / PACF Diagnostics | Model Evaluation Comparison |
|---|---|
| ![ACF and PACF](charts/fig2_acf_pacf.png) | ![Model Evaluation](charts/fig3_model_evaluation_comparison.png) |

| Future 30-Day Forecast (95% CI) | Residual Diagnostics |
|---|---|
| ![30-Day Forecast](charts/fig4_future_30day_forecast.png) | ![Residuals Diagnostics](charts/fig5_residuals_diagnostics.png) |

---

## Pipeline Architecture

```mermaid
flowchart LR
    A["240-Day Dataset\n(daily_student_attendance.csv)"] --> B["EDA, ADF Test &\nSeasonal Decomposition (m=6)"]
    B --> C["Chronological 85/15 Split\n& Lag/Rolling Features"]
    C --> D["Model Arena\nNaive · HW · SARIMA · RF"]
    D --> E["30-Day Forecast +\n95% CI Compliance Alerts"]
```

## Quickstart
```bash
pip install pandas numpy scikit-learn statsmodels matplotlib seaborn
python time_series_analysis.py
```
Key outputs: `analysis_summary.json`, `future_30day_attendance_forecast.csv`, `charts/*.png`, and full reports (`PROJECT_REPORT.md`, `PRESENTATION_SCRIPT.md`).
