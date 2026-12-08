"""
Time Series Analysis & Predictive Modeling Pipeline
Project: Smart Student Attendance Forecasting System
Institution: Dr. D. Y. Patil Arts, Commerce & Science College, Pimpri
Department: Department of Computer Science
Class: M.Sc. (Data Science) Sem-III | Academic Year 2026-27 | Roll No: 5
"""

import os
import json
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from statsmodels.tsa.stattools import adfuller, acf, pacf
from statsmodels.tsa.seasonal import seasonal_decompose
from statsmodels.tsa.holtwinters import ExponentialSmoothing
from statsmodels.tsa.statespace.sarimax import SARIMAX
from statsmodels.graphics.tsaplots import plot_acf, plot_pacf

from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.ensemble import RandomForestRegressor

# Set styling
plt.style.use('seaborn-v0_8-whitegrid' if 'seaborn-v0_8-whitegrid' in plt.style.available else 'default')
plt.rcParams['font.sans-serif'] = 'Arial'
plt.rcParams['axes.edgecolor'] = '#cccccc'
plt.rcParams['axes.linewidth'] = 0.8

CHARTS_DIR = "charts"
os.makedirs(CHARTS_DIR, exist_ok=True)

def calculate_mape(y_true, y_pred):
    y_true, y_pred = np.array(y_true), np.array(y_pred)
    return np.mean(np.abs((y_true - y_pred) / y_true)) * 100

def run_pipeline():
    print("=" * 70)
    print(" SMART STUDENT ATTENDANCE FORECASTING SYSTEM - TIME SERIES PIPELINE ")
    print("=" * 70)
    
    # 1. Load Data
    data_path = "daily_student_attendance.csv"
    df = pd.read_csv(data_path)
    df['Date'] = pd.to_datetime(df['Date'])
    df = df.sort_values('Date').reset_index(drop=True)
    df['Day_Index'] = np.arange(1, len(df) + 1)
    
    total_records = len(df)
    print(f"Loaded {total_records} attendance records from {df['Date'].min().date()} to {df['Date'].max().date()}.")
    
    # Target variable
    series = df['Attendance_Percentage']
    
    # 2. Descriptive Statistics
    desc_stats = {
        "Count": int(series.count()),
        "Mean": float(round(series.mean(), 2)),
        "Std_Dev": float(round(series.std(), 2)),
        "Median": float(round(series.median(), 2)),
        "Min": float(round(series.min(), 2)),
        "Max": float(round(series.max(), 2)),
        "IQR": float(round(series.quantile(0.75) - series.quantile(0.25), 2)),
        "Skewness": float(round(series.skew(), 2)),
        "Kurtosis": float(round(series.kurt(), 2))
    }
    print("\nDescriptive Statistics of Attendance Percentage:")
    for k, v in desc_stats.items():
        print(f"  - {k}: {v}")
        
    # 3. Stationarity Testing (Augmented Dickey-Fuller)
    adf_result = adfuller(series.dropna())
    adf_summary = {
        "ADF_Statistic": float(round(adf_result[0], 4)),
        "p_value": float(round(adf_result[1], 4)),
        "Used_Lags": int(adf_result[2]),
        "Observations": int(adf_result[3]),
        "Critical_Values": {k: float(round(v, 4)) for k, v in adf_result[4].items()},
        "Is_Stationary": bool(adf_result[1] < 0.05)
    }
    print("\nAugmented Dickey-Fuller (ADF) Stationarity Test:")
    print(f"  ADF Statistic: {adf_summary['ADF_Statistic']}")
    print(f"  p-value: {adf_summary['p_value']}")
    print(f"  Stationary at alpha=0.05: {'YES (Reject H0)' if adf_summary['Is_Stationary'] else 'NO (Accept H0)'}")
    
    # 4. Exploratory Visualizations & Seasonal Decomposition
    # Weekly seasonality (6 instructional days per academic week)
    seasonal_period = 6
    decomp = seasonal_decompose(series, model='additive', period=seasonal_period)
    
    fig, axes = plt.subplots(4, 1, figsize=(12, 10), sharex=True)
    fig.suptitle('Time Series Decomposition of Daily Student Attendance (Period = 6 Days)', fontsize=14, fontweight='bold', color='#800000')
    
    axes[0].plot(df['Date'], decomp.observed, color='#1f77b4', lw=1.5)
    axes[0].set_ylabel('Observed (%)', fontweight='bold')
    axes[0].grid(True, alpha=0.3)
    
    axes[1].plot(df['Date'], decomp.trend, color='#ff7f0e', lw=2)
    axes[1].set_ylabel('Trend (%)', fontweight='bold')
    axes[1].grid(True, alpha=0.3)
    
    axes[2].plot(df['Date'], decomp.seasonal, color='#2ca02c', lw=1.2)
    axes[2].set_ylabel('Seasonal (%)', fontweight='bold')
    axes[2].grid(True, alpha=0.3)
    
    axes[3].plot(df['Date'], decomp.resid, color='#d62728', lw=1, marker='.', markersize=4, linestyle='None')
    axes[3].axhline(0, color='black', linestyle='--', alpha=0.6)
    axes[3].set_ylabel('Residuals', fontweight='bold')
    axes[3].set_xlabel('Academic Date', fontweight='bold')
    axes[3].grid(True, alpha=0.3)
    
    plt.tight_layout()
    decomp_fig_path = os.path.join(CHARTS_DIR, "fig1_eda_and_decomposition.png")
    plt.savefig(decomp_fig_path, dpi=300)
    plt.close()
    print(f"Saved Decomposition Plot to {decomp_fig_path}")
    
    # Day-of-week Distribution Plot
    plt.figure(figsize=(9, 5))
    day_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday']
    palette = ['#4A90E2', '#50E3C2', '#B8E986', '#F8E71C', '#F5A623', '#D0021B']
    sns.boxplot(x='DayOfWeek', y='Attendance_Percentage', data=df, order=day_order, palette='Set2')
    plt.title('Daily Student Attendance Distribution by Day of Week', fontsize=13, fontweight='bold', color='#800000')
    plt.xlabel('Day of the Academic Week', fontweight='bold')
    plt.ylabel('Attendance Percentage (%)', fontweight='bold')
    plt.grid(True, alpha=0.3, axis='y')
    dow_fig_path = os.path.join(CHARTS_DIR, "fig_day_of_week_distribution.png")
    plt.savefig(dow_fig_path, dpi=300)
    plt.close()
    print(f"Saved Day of Week Boxplot to {dow_fig_path}")

    # 5. ACF and PACF Plots
    fig, axes = plt.subplots(1, 2, figsize=(14, 4.5))
    plot_acf(series.dropna(), lags=30, ax=axes[0], color='#800000', title='Autocorrelation Function (ACF)')
    axes[0].set_xlabel('Lag (Instructional Days)', fontweight='bold')
    axes[0].set_ylabel('Autocorrelation', fontweight='bold')
    axes[0].grid(True, alpha=0.3)
    
    plot_pacf(series.dropna(), lags=30, ax=axes[1], color='#1f77b4', method='ywm', title='Partial Autocorrelation Function (PACF)')
    axes[1].set_xlabel('Lag (Instructional Days)', fontweight='bold')
    axes[1].set_ylabel('Partial Autocorrelation', fontweight='bold')
    axes[1].grid(True, alpha=0.3)
    
    plt.tight_layout()
    acf_pacf_path = os.path.join(CHARTS_DIR, "fig2_acf_pacf.png")
    plt.savefig(acf_pacf_path, dpi=300)
    plt.close()
    print(f"Saved ACF/PACF Plot to {acf_pacf_path}")
    
    # 6. Train-Test Split (85% Train, 15% Test)
    split_idx = int(len(df) * 0.85)
    train_df = df.iloc[:split_idx].copy()
    test_df = df.iloc[split_idx:].copy()
    
    train_y = train_df['Attendance_Percentage']
    test_y = test_df['Attendance_Percentage']
    test_dates = test_df['Date']
    
    print(f"\nTrain Set Size: {len(train_df)} days | Test Set Size: {len(test_df)} days")
    
    # 7. Model Implementations
    results = {}
    test_predictions = {}
    
    # Model 1: Seasonal Naive Baseline (Lag-6 persistence)
    # y_hat(t) = y(t - 6)
    seasonal_naive_preds = []
    full_series = df['Attendance_Percentage'].values
    for idx in range(split_idx, len(df)):
        seasonal_naive_preds.append(full_series[idx - seasonal_period])
    seasonal_naive_preds = np.array(seasonal_naive_preds)
    test_predictions['Seasonal Naive'] = seasonal_naive_preds
    
    mae_naive = mean_absolute_error(test_y, seasonal_naive_preds)
    rmse_naive = np.sqrt(mean_squared_error(test_y, seasonal_naive_preds))
    mape_naive = calculate_mape(test_y, seasonal_naive_preds)
    r2_naive = r2_score(test_y, seasonal_naive_preds)
    results['Seasonal Naive'] = {'MAE': round(mae_naive, 3), 'RMSE': round(rmse_naive, 3), 'MAPE': round(mape_naive, 2), 'R2': round(r2_naive, 3)}
    
    # Model 2: Holt-Winters Exponential Smoothing (Triple ES)
    # Additive Trend and Additive Seasonality with period=6
    hw_model = ExponentialSmoothing(
        train_y,
        trend='add',
        seasonal='add',
        seasonal_periods=seasonal_period,
        initialization_method='estimated'
    ).fit()
    hw_preds = hw_model.forecast(len(test_df)).values
    test_predictions['Holt-Winters'] = hw_preds
    
    mae_hw = mean_absolute_error(test_y, hw_preds)
    rmse_hw = np.sqrt(mean_squared_error(test_y, hw_preds))
    mape_hw = calculate_mape(test_y, hw_preds)
    r2_hw = r2_score(test_y, hw_preds)
    results['Holt-Winters'] = {'MAE': round(mae_hw, 3), 'RMSE': round(rmse_hw, 3), 'MAPE': round(mape_hw, 2), 'R2': round(r2_hw, 3)}
    
    # Model 3: SARIMA (Seasonal ARIMA)
    # Order (1, 0, 1) x (1, 1, 1, 6)
    sarima_order = (1, 0, 1)
    sarima_seasonal_order = (1, 1, 1, seasonal_period)
    sarima_model = SARIMAX(
        train_y,
        order=sarima_order,
        seasonal_order=sarima_seasonal_order,
        enforce_stationarity=False,
        enforce_invertibility=False
    ).fit(disp=False)
    
    sarima_forecast_obj = sarima_model.get_forecast(steps=len(test_df))
    sarima_preds = sarima_forecast_obj.predicted_mean.values
    sarima_ci = sarima_forecast_obj.conf_int()
    test_predictions['SARIMA'] = sarima_preds
    
    mae_sarima = mean_absolute_error(test_y, sarima_preds)
    rmse_sarima = np.sqrt(mean_squared_error(test_y, sarima_preds))
    mape_sarima = calculate_mape(test_y, sarima_preds)
    r2_sarima = r2_score(test_y, sarima_preds)
    results['SARIMA'] = {'MAE': round(mae_sarima, 3), 'RMSE': round(rmse_sarima, 3), 'MAPE': round(mape_sarima, 2), 'R2': round(r2_sarima, 3)}
    
    # Model 4: Machine Learning (Random Forest with Feature Engineering)
    ml_df = df.copy()
    ml_df['Lag_1'] = ml_df['Attendance_Percentage'].shift(1)
    ml_df['Lag_2'] = ml_df['Attendance_Percentage'].shift(2)
    ml_df['Lag_6'] = ml_df['Attendance_Percentage'].shift(6)
    ml_df['Rolling_Mean_6'] = ml_df['Attendance_Percentage'].shift(1).rolling(window=6).mean()
    ml_df['DayOfWeek_Num'] = ml_df['Date'].dt.weekday
    ml_df['Month'] = ml_df['Date'].dt.month
    
    feature_cols = ['Lag_1', 'Lag_2', 'Lag_6', 'Rolling_Mean_6', 'DayOfWeek_Num', 'Month', 'Is_Exam_Period', 'Is_Assignment_Deadline']
    ml_clean = ml_df.dropna().copy()
    
    # Align train and test for ML
    ml_train = ml_clean[ml_clean['Date'].isin(train_df['Date'])].copy()
    ml_test = ml_clean[ml_clean['Date'].isin(test_df['Date'])].copy()
    
    rf = RandomForestRegressor(n_estimators=100, max_depth=6, random_state=42)
    rf.fit(ml_train[feature_cols], ml_train['Attendance_Percentage'])
    rf_preds = rf.predict(ml_test[feature_cols])
    test_predictions['Random Forest'] = rf_preds
    
    mae_rf = mean_absolute_error(ml_test['Attendance_Percentage'], rf_preds)
    rmse_rf = np.sqrt(mean_squared_error(ml_test['Attendance_Percentage'], rf_preds))
    mape_rf = calculate_mape(ml_test['Attendance_Percentage'], rf_preds)
    r2_rf = r2_score(ml_test['Attendance_Percentage'], rf_preds)
    results['Random Forest'] = {'MAE': round(mae_rf, 3), 'RMSE': round(rmse_rf, 3), 'MAPE': round(mape_rf, 2), 'R2': round(r2_rf, 3)}
    
    # Print Comparison Table
    print("\n" + "=" * 55)
    print(" MODEL PERFORMANCE EVALUATION MATRIX ")
    print("=" * 55)
    print(f"{'Model':<20} | {'MAE (%)':<10} | {'RMSE (%)':<10} | {'MAPE (%)':<10} | {'R² Score':<10}")
    print("-" * 55)
    for model_name, m in results.items():
        print(f"{model_name:<20} | {m['MAE']:<10} | {m['RMSE']:<10} | {m['MAPE']:<10} | {m['R2']:<10}")
    print("=" * 55)
    
    # 8. Model Comparison Plot on Test Set
    plt.figure(figsize=(13, 6))
    plt.plot(test_dates, test_y, label='Actual Attendance', color='black', lw=2.2, marker='o', markersize=4)
    plt.plot(test_dates, test_predictions['Seasonal Naive'], label='Seasonal Naive Baseline', linestyle=':', color='gray', alpha=0.7)
    plt.plot(test_dates, test_predictions['Holt-Winters'], label=f"Holt-Winters (MAPE: {results['Holt-Winters']['MAPE']}%)", linestyle='--', color='#2ca02c', lw=1.8)
    plt.plot(test_dates, test_predictions['SARIMA'], label=f"SARIMA(1,0,1)(1,1,1)[6] (MAPE: {results['SARIMA']['MAPE']}%)", color='#d62728', lw=2)
    plt.plot(test_dates, test_predictions['Random Forest'], label=f"Random Forest (MAPE: {results['Random Forest']['MAPE']}%)", linestyle='-.', color='#1f77b4', lw=1.8)
    
    plt.title('Out-of-Sample Test Set Forecasting Comparison (M.Sc. Data Science Attendance)', fontsize=13, fontweight='bold', color='#800000')
    plt.xlabel('Academic Working Date', fontweight='bold')
    plt.ylabel('Attendance Percentage (%)', fontweight='bold')
    plt.legend(frameon=True, facecolor='white', framealpha=0.9, loc='upper left')
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    eval_fig_path = os.path.join(CHARTS_DIR, "fig3_model_evaluation_comparison.png")
    plt.savefig(eval_fig_path, dpi=300)
    plt.close()
    print(f"Saved Evaluation Comparison to {eval_fig_path}")
    
    # 9. Retrain Best Performing Model (SARIMA) on Full Dataset for 30-Day Future Forecast
    print("\nFitting Best Model (SARIMA) on Full Dataset for 30-Day Operational Forecast...")
    full_sarima = SARIMAX(
        series,
        order=sarima_order,
        seasonal_order=sarima_seasonal_order,
        enforce_stationarity=False,
        enforce_invertibility=False
    ).fit(disp=False)
    
    forecast_horizon = 30
    future_forecast = full_sarima.get_forecast(steps=forecast_horizon)
    future_mean = future_forecast.predicted_mean
    future_ci = future_forecast.conf_int()
    
    # Create future instructional dates (skipping Sundays)
    last_date = df['Date'].max()
    future_dates = []
    curr = last_date
    while len(future_dates) < forecast_horizon:
        curr += pd.Timedelta(days=1)
        if curr.weekday() != 6:  # Skip Sunday
            future_dates.append(curr)
            
    future_df = pd.DataFrame({
        'Date': future_dates,
        'DayOfWeek': [d.strftime('%A') for d in future_dates],
        'Forecasted_Attendance_Pct': np.round(future_mean.values, 2),
        'Lower_CI_95': np.round(np.clip(future_ci.iloc[:, 0].values, 40, 100), 2),
        'Upper_CI_95': np.round(np.clip(future_ci.iloc[:, 1].values, 40, 100), 2)
    })
    future_df['Expected_Present_Students'] = np.round(future_df['Forecasted_Attendance_Pct'] * 60 / 100).astype(int)
    future_df['Expected_Absentees'] = 60 - future_df['Expected_Present_Students']
    
    # Flag potential low-attendance alert days (< 75% threshold mandated by university)
    future_df['Attendance_Alert'] = future_df['Forecasted_Attendance_Pct'].apply(lambda x: "CRITICAL (<75%)" if x < 75 else "NORMAL")
    future_df.to_csv("future_30day_attendance_forecast.csv", index=False)
    print(f"Saved 30-Day Future Attendance Forecast to future_30day_attendance_forecast.csv")
    
    # Plot Future Forecast with 95% Confidence Intervals
    plt.figure(figsize=(13, 6))
    # Plot historical last 40 days
    recent_history = df.tail(45)
    plt.plot(recent_history['Date'], recent_history['Attendance_Percentage'], label='Historical Actual Attendance', color='#333333', lw=2)
    plt.plot(future_df['Date'], future_df['Forecasted_Attendance_Pct'], label='SARIMA 30-Day Future Forecast', color='#800000', lw=2.5, marker='s', markersize=4)
    plt.fill_between(future_df['Date'], future_df['Lower_CI_95'], future_df['Upper_CI_95'], color='#800000', alpha=0.18, label='95% Confidence Interval')
    
    # 75% University Minimum Attendance Benchmark Line
    plt.axhline(75, color='red', linestyle='--', lw=1.5, label='75% Statutory Attendance Threshold')
    
    plt.title('30-Day Forward Forecast of Student Attendance with 95% Confidence Band', fontsize=13, fontweight='bold', color='#800000')
    plt.xlabel('Academic Working Date', fontweight='bold')
    plt.ylabel('Attendance Percentage (%)', fontweight='bold')
    plt.legend(frameon=True, facecolor='white', framealpha=0.9, loc='lower left')
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    future_fig_path = os.path.join(CHARTS_DIR, "fig4_future_30day_forecast.png")
    plt.savefig(future_fig_path, dpi=300)
    plt.close()
    print(f"Saved Future Forecast Plot to {future_fig_path}")
    
    # 10. Residual Diagnostics
    residuals = full_sarima.resid.dropna()
    fig, axes = plt.subplots(2, 2, figsize=(12, 8))
    fig.suptitle('SARIMA Model Residual Diagnostics & Validation', fontsize=14, fontweight='bold', color='#800000')
    
    axes[0, 0].plot(residuals, color='#1f77b4', lw=1)
    axes[0, 0].axhline(0, color='red', linestyle='--')
    axes[0, 0].set_title('Standardized Residuals Over Time', fontweight='bold')
    axes[0, 0].grid(True, alpha=0.3)
    
    sns.histplot(residuals, kde=True, ax=axes[0, 1], color='#2ca02c')
    axes[0, 1].set_title('Histogram plus Estimated Density', fontweight='bold')
    axes[0, 1].grid(True, alpha=0.3)
    
    from statsmodels.graphics.gofplots import qqplot
    qqplot(residuals, line='s', ax=axes[1, 0])
    axes[1, 0].set_title('Normal Q-Q Plot', fontweight='bold')
    axes[1, 0].grid(True, alpha=0.3)
    
    plot_acf(residuals, lags=25, ax=axes[1, 1], color='#800000')
    axes[1, 1].set_title('Residual Autocorrelation (ACF)', fontweight='bold')
    axes[1, 1].grid(True, alpha=0.3)
    
    plt.tight_layout()
    resid_fig_path = os.path.join(CHARTS_DIR, "fig5_residuals_diagnostics.png")
    plt.savefig(resid_fig_path, dpi=300)
    plt.close()
    print(f"Saved Residual Diagnostics Plot to {resid_fig_path}")
    
    # Save Pipeline Summary Data to JSON for the report
    future_df_export = future_df.head(10).copy()
    future_df_export['Date'] = future_df_export['Date'].dt.strftime('%Y-%m-%d')
    summary_output = {
        "metadata": {
            "project_name": "Smart Student Attendance Forecasting System",
            "college": "Dr. D. Y. Patil Arts, Commerce & Science College, Pimpri",
            "department": "Department of Computer Science",
            "program": "M.Sc. (Data Science) Sem-III",
            "academic_year": "2026-27",
            "roll_no": 5,
            "subject": "Predictive Analysis Theory"
        },
        "descriptive_statistics": desc_stats,
        "stationarity_test": adf_summary,
        "evaluation_metrics": results,
        "best_model": "SARIMA(1,0,1)(1,1,1)[6]",
        "sample_future_forecast": future_df_export.to_dict(orient='records')
    }
    
    with open("analysis_summary.json", "w") as f:
        json.dump(summary_output, f, indent=4)
        
    print("\nPipeline executed successfully! Summary exported to analysis_summary.json.")

if __name__ == '__main__':
    run_pipeline()
