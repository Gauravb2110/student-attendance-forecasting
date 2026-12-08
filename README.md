# Smart Student Attendance Forecasting System

End-to-end time-series predictive analytics framework modeling 240 active instructional days for an M.Sc. Data Science cohort under SPPU 75% minimum attendance compliance rules.

## Pipeline & Benchmarks
- **Stationarity & Decomposition:** Augmented Dickey-Fuller test (`ADF = -3.1676, p = 0.0219`) and additive weekly seasonal decomposition (`m = 6`).
- **Benchmarked Models (Chronological 85/15 Holdout):**
  - **Random Forest Regressor** (lag + rolling + calendar + exam/weather features): **MAPE 3.45%**, **RMSE 3.694%**, **MAE 2.915%**, **R2 0.806**
  - **SARIMA(1,0,1)(1,1,1)[6]**: 30-day forward forecast with 95% confidence intervals
  - **Seasonal Naive** & **Holt-Winters Triple Exponential Smoothing**

## Run
```bash
pip install pandas numpy scikit-learn statsmodels matplotlib seaborn
python time_series_analysis.py
```
