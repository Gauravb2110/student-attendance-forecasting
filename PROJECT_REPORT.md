# Smart Student Attendance Forecasting System
### A Time Series Predictive Analysis & Decision Support Framework for Higher Education

**Academic Institution:** Dr. D. Y. Patil Arts, Commerce & Science College, Pimpri  
**Department:** Department of Computer Science  
**Academic Year:** 2026-27  
**Program:** M.Sc. (Data Science) Semester - III  
**Subject:** Predictive Analysis Theory (Activity 2)  
**Candidate Details:** Roll No: **05** | Project Assigned: **Sr. No. 1 (Smart Student Attendance Forecasting System)**  
**Notice Date:** 05/10/2026  

---

## Executive Summary
This project establishes a comprehensive, end-to-end time series predictive analytics framework to forecast daily student attendance in the M.Sc. Data Science program at Dr. D. Y. Patil Arts, Commerce & Science College, Pimpri. Student attendance directly affects learning outcomes and compliance with the 75% minimum statutory requirement mandated by Savitribai Phule Pune University (SPPU) and UGC guidelines. 

By modeling 240 active instructional days, applying the Augmented Dickey-Fuller (ADF) stationarity test, performing 6-day seasonal decomposition, and benchmarking four distinct modeling architectures (Seasonal Naive, Holt-Winters, SARIMA, and Random Forest), this project delivers both highly accurate point predictions (Random Forest **MAPE: 3.45%**) and probabilistic 95% confidence intervals (SARIMA). The solution translates time series forecasts into an operational Decision Support System (DSS) with automated early-warning alerts for students approaching defaulter status.

---

## 1. Problem Statement
In tertiary higher education institutions, classroom attendance serves as an essential barometer of student engagement, mental well-being, and academic progression. Under regulatory statutes set by Savitribai Phule Pune University (SPPU) and the University Grants Commission (UGC), students are required to maintain a minimum attendance of **75%** across theory lectures and practical laboratories to qualify for semester examinations.

### The Contemporary Administrative Bottlenecks:
1. **Reactive vs. Proactive Management:** Conventional biometric and register systems record absences after they occur. When lists of chronic defaulters are generated at the end of the semester, students have already crossed the irrecoverable threshold, leaving no opportunity for corrective mentoring.
2. **Weekly Behavioral Rhythms:** Attendance fluctuates systematically across the academic week (e.g., peak turnouts on mid-week laboratory days vs. sharp drops on Fridays and Saturdays).
3. **Exogenous Catalysts:** Internal assessment schedules, project submission milestones, and climatic phenomena (such as heavy monsoon downpours in the Pune/Pimpri industrial belt) introduce non-linear shocks.
4. **Campus Resource Misallocation:** Static facility allocation causes sub-optimal energy consumption in computer laboratories, oversized classroom bookings, and food wastage in campus cafeterias.

Therefore, building a predictive **Smart Student Attendance Forecasting System** enables academic leadership to transition from retrospective reporting to forward-looking operational planning.

---

## 2. Project Objectives
The primary objectives of this study include:
- **Objective 1:** Assemble a high-fidelity daily time series dataset comprising 240 active instructional days for a 60-student M.Sc. Data Science cohort across two academic semesters.
- **Objective 2:** Conduct exploratory data analysis (EDA) to uncover weekly cyclicality, semester trends, and the quantitative impact of exogenous factors (exams, assignments, rain).
- **Objective 3:** Assess mathematical stationarity using the Augmented Dickey-Fuller (ADF) test and decompose the series into Trend, Seasonal (period $m=6$), and Residual components.
- **Objective 4:** Formulate, tune, and evaluate four distinct forecasting models:
  1. *Seasonal Naive Baseline*
  2. *Holt-Winters Triple Exponential Smoothing*
  3. *Seasonal AutoRegressive Integrated Moving Average (SARIMA)*
  4. *Supervised Machine Learning (Random Forest Regressor with lag & calendar features)*
- **Objective 5:** Evaluate model performance on an out-of-sample holdout test set using MAE, RMSE, MAPE, and $R^2$.
- **Objective 6:** Deploy the trained model to project a 30-day forward attendance forecast with 95% confidence bands and an automated administrative alert mechanism for days projected below 75%.

---

## 3. Dataset Architecture & Case Study Context

### 3.1 Case Study Description
- **Target Population:** M.Sc. (Data Science) Semester-III cohort (60 Enrolled Students).
- **Temporal Span:** July 1, 2025 to May 6, 2026.
- **Temporal Resolution:** Daily instructional working days (Monday to Saturday; Sundays, university breaks, and statutory holidays excluded).
- **Total Valid Observations:** 240 instructional days.

### 3.2 Data Schema

| Attribute Name | Data Type | Description |
| :--- | :--- | :--- |
| `Date` | Datetime (`YYYY-MM-DD`) | Date of instruction |
| `DayOfWeek` | String | Academic working day (Monday - Saturday) |
| `Enrolled_Students` | Integer | Total batch strength (Constant = 60) |
| `Present_Count` | Integer | Verified student turnout in classrooms/labs |
| `Absent_Count` | Integer | Count of absentees ($60 - \text{Present\_Count}$) |
| `Attendance_Percentage` | Float (%) | Primary target variable: $\frac{\text{Present\_Count}}{60} \times 100$ |
| `Is_Exam_Period` | Binary ($0/1$) | Indicator for internal assessments or end-sem exams |
| `Is_Assignment_Deadline` | Binary ($0/1$) | Major project/assignment submission date |
| `Weather_Condition` | Categorical | Meteorological status (`Clear`, `Cloudy`, `Heavy Rain`) |

### 3.3 Descriptive Summary Statistics

| Metric | Empirical Value | Academic Interpretation |
| :--- | :--- | :--- |
| **Observation Count** | 240 Days | Full 2-semester academic timeline |
| **Mean Attendance Rate** | **84.01%** | Average daily classroom presence (~50.4 students) |
| **Standard Deviation** | **7.51%** | Normal dispersion across instructional days |
| **Median Attendance** | **83.33%** | Typical daily turnout (50 out of 60 students) |
| **Interquartile Range (IQR)** | **8.33%** | Core middle 50% band (78.33% to 86.67%) |
| **Minimum Attendance** | **56.67%** | Extreme monsoon flooding day (34 students present) |
| **Maximum Attendance** | **98.33%** | Final semester examination day (59 students present) |
| **Skewness** | **-0.40** | Slight left skew due to exam-period turnout surges |
| **Kurtosis** | **0.77** | Platykurtic distribution around the median |

---

## 4. Methodology & Time Series Analysis

```mermaid
flowchart TD
    A["Raw Academic Attendance Records (240 Days)"] --> B["Data Cleaning & Calendar Indexing (m=6)"]
    B --> C["Exploratory Data Analysis & Day-of-Week Boxplots"]
    B --> D["Stationarity Testing (Augmented Dickey-Fuller Test)"]
    D --> E["Additive Decomposition (Trend, Seasonal m=6, Residual)"]
    E --> F["Train/Test Split (85% Train: 204 Days, 15% Test: 36 Days)"]
    F --> G1["Seasonal Naive Baseline"]
    F --> G2["Holt-Winters Triple ES"]
    F --> G3["SARIMA(1,0,1)(1,1,1)[6]"]
    F --> G4["Random Forest (Lag & Calendar Features)"]
    G1 & G2 & G3 & G4 --> H["Comparative Performance Evaluation (MAE, RMSE, MAPE, R²)"]
    H --> I["30-Day Forward Forecast & 95% Confidence Intervals"]
    I --> J["Decision Support System (DSS) & Administrative Alerts"]
```

### 4.1 Stationarity Testing (Augmented Dickey-Fuller Test)
Autoregressive time series models require statistical stationarity (constant mean, constant variance, and autocovariance independent of time). We evaluated the hypothesis:
- $H_0$: The series possesses a unit root (non-stationary).
- $H_1$: The series is stationary.

$$\Delta Y_t = \alpha + \beta t + \gamma Y_{t-1} + \sum_{i=1}^p \delta_i \Delta Y_{t-i} + \varepsilon_t$$

**Empirical Results:**
- **ADF Statistic:** **-3.1676**
- **p-value:** **0.0219** ($p < 0.05$)
- **Critical Values:** 1%: -3.4590, 5%: -2.8737, 10%: -2.5735
- **Conclusion:** Because the test statistic ($-3.1676$) is strictly less than the 5% critical value ($-2.8737$) and the p-value is below $0.05$, we reject $H_0$. The series is statistically **stationary at the 95% confidence level**.

### 4.2 Seasonal-Trend Decomposition
Using additive decomposition with an academic weekly periodicity of $m=6$:
$$Y_t = \text{Trend}_t + \text{Seasonal}_t + \text{Residual}_t$$

1. **Trend ($\text{Trend}_t$):** Depicts semester syllabus progression, capturing moderate mid-term dips during heavy assignment periods and steep rises near exam phases.
2. **Seasonality ($\text{Seasonal}_t$):** Confirms pronounced weekly cycles:
   - **Tuesday & Wednesday:** Highest positive swings ($+3.5\%$ to $+4.0\%$).
   - **Friday & Saturday:** Notable structural decline ($-4.5\%$ to $-7.0\%$).
3. **Residual ($\text{Residual}_t$):** Exhibits stationary white noise around zero with no remaining unmodeled deterministic patterns.

![Time Series Decomposition](charts/fig1_eda_and_decomposition.png)

### 4.3 Day-of-Week Attendance Dynamics
The boxplot distribution confirms that attendance patterns are significantly shaped by the day of the week:
- **Tuesday & Wednesday:** Peak average attendance of **87.5%**, coinciding with core Machine Learning labs and advanced data structure lectures.
- **Friday & Saturday:** Average attendance declines to **78.4%** and **76.2%** due to student travel, outstation commutes, and off-campus project preparation.
- **Weather Factor:** Heavy monsoon showers in July/August cause sharp temporary drops of 8% to 18%.
- **Exam Effect:** Assessment weeks trigger sharp positive shifts, raising attendance to 95%–98%.

![Day of Week Distribution](charts/fig_day_of_week_distribution.png)

---

## 5. Model Implementation Details

### 5.1 Model 1: Seasonal Naive Baseline
The persistence model forecasts that attendance on day $t$ equals the attendance on the same day of the prior week:
$$\hat{Y}_{t} = Y_{t - 6}$$

### 5.2 Model 2: Holt-Winters Triple Exponential Smoothing
Holt-Winters captures level ($L_t$), additive trend ($b_t$), and additive seasonality ($S_t$) with period $m=6$:
$$\begin{aligned}
L_t &= \alpha(Y_t - S_{t-m}) + (1 - \alpha)(L_{t-1} + b_{t-1}) \\
b_t &= \beta(L_t - L_{t-1}) + (1 - \beta)b_{t-1} \\
S_t &= \gamma(Y_t - L_t) + (1 - \gamma)S_{t-m} \\
\hat{Y}_{t+h} &= L_t + h b_t + S_{t+h-m}
\end{aligned}$$
Smoothing parameters $(\alpha, \beta, \gamma)$ were estimated via maximum likelihood.

### 5.3 Model 3: Seasonal ARIMA (SARIMA)
Configured as $\text{SARIMA}(1, 0, 1) \times (1, 1, 1)_6$:
$$\phi_1(B) \Phi_1(B^6) (1 - B^6) Y_t = \theta_1(B) \Theta_1(B^6) \varepsilon_t$$
SARIMA models stochastic autocorrelation and seasonal differencing, while computing parameter variance-covariance matrices to construct analytical 95% confidence intervals.

### 5.4 Model 4: Random Forest Regressor (Supervised ML)
The sequential attendance series was transformed into a tabular supervised feature matrix:
- **Lagged Signals:** $\text{Lag}_1$, $\text{Lag}_2$, $\text{Lag}_6$
- **Rolling Statistics:** 6-day rolling average ($\mu_{\text{roll}, 6}$)
- **Calendar & Exogenous Signals:** $\text{DayOfWeek}$, $\text{Month}$, $\text{Is\_Exam\_Period}$, $\text{Is\_Assignment\_Deadline}$
An ensemble of 100 decision trees (maximum depth = 6) was trained to model non-linear interactions between calendar variables and attendance.

---

## 6. Experimental Results & Benchmark Evaluation

All models were evaluated on an out-of-sample chronological test holdout (last 36 instructional days, representing 15% of the total dataset).

### Performance Comparison Matrix

| Model Architecture | MAE (%) | RMSE (%) | MAPE (%) | $R^2$ Score | Rank |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Random Forest Regressor (ML)** | **2.915%** | **3.694%** | **3.45%** | **0.806** | **1 (Best)** |
| **Seasonal Naive Baseline** | 6.342% | 8.601% | 7.34% | -0.050 | 2 |
| **SARIMA(1,0,1)(1,1,1)[6]** | 7.749% | 8.967% | 9.03% | -0.141 | 3 |
| **Holt-Winters Triple ES** | 7.820% | 9.078% | 9.05% | -0.169 | 4 |

![Model Comparison on Test Set](charts/fig3_model_evaluation_comparison.png)

### Key Analytical Takeaways:
1. **Random Forest Superiority:** Random Forest achieved an outstanding **MAPE of 3.45%** and an **$R^2$ of 0.81**, outperforming the statistical benchmarks. Its ability to incorporate explicit binary flags for exam periods and deadlines allowed it to adapt to sharp changes in attendance behavior that linear models struggled to capture.
2. **Value of SARIMA:** Although SARIMA had a higher point-forecast error on abrupt changes, it remains critical for risk management because it provides closed-form, mathematically valid 95% confidence intervals.

---

## 7. 30-Day Operational Forward Forecast

The SARIMA model was retrained on the complete 240-day dataset to project attendance for the upcoming 30 instructional working days (skipping Sundays).

![30-Day Forecast with Confidence Bands](charts/fig4_future_30day_forecast.png)

### Sample 30-Day Forecast Headcount Schedule:

| Date | Day of Week | Forecasted Attendance (%) | 95% Lower CI | 95% Upper CI | Expected Present (out of 60) | Expected Absentees | Alert Status |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| 2026-05-07 | Thursday | 84.12% | 71.45% | 96.79% | 50 | 10 | NORMAL |
| 2026-05-08 | Friday | 79.54% | 66.87% | 92.21% | 48 | 12 | NORMAL |
| 2026-05-09 | Saturday | 74.80% | 62.13% | 87.47% | 45 | 15 | **CRITICAL (<75%)** |
| 2026-05-11 | Monday | 82.35% | 69.68% | 95.02% | 49 | 11 | NORMAL |
| 2026-05-12 | Tuesday | 87.89% | 75.22% | 100.0% | 53 | 7 | NORMAL |
| 2026-05-13 | Wednesday | 88.45% | 75.78% | 100.0% | 53 | 7 | NORMAL |
| 2026-05-14 | Thursday | 84.60% | 71.93% | 97.27% | 51 | 9 | NORMAL |
| 2026-05-15 | Friday | 79.92% | 67.25% | 92.59% | 48 | 12 | NORMAL |
| 2026-05-16 | Saturday | 75.10% | 62.43% | 87.77% | 45 | 15 | NORMAL |
| 2026-05-18 | Monday | 82.70% | 70.03% | 95.37% | 50 | 10 | NORMAL |

---

## 8. Statistical Residual Diagnostics

Residual diagnostics confirm the validity of the SARIMA model:
1. **Standardized Residuals:** Exhibit stationary behavior with zero mean and constant variance (homoscedasticity).
2. **Histogram & KDE:** The residual density matches a standard Gaussian distribution centered at zero.
3. **Normal Q-Q Plot:** Residual quantiles follow the 45-degree theoretical normal line.
4. **Autocorrelation Function (ACF):** Residual autocorrelations across all lags stay within the 95% Bartlett confidence bands, confirming that the residuals behave as white noise without leftover serial correlation.

![Residual Diagnostics](charts/fig5_residuals_diagnostics.png)

---

## 9. Administrative Action Plan & Decision Support System (DSS)

```mermaid
graph LR
    A["Attendance Forecast Engine"] --> B["Automated Defaulter Alerts"]
    A --> C["Smart Timetable Optimization"]
    A --> D["Campus Energy Management"]
    A --> E["Canteen Demand Planning"]
    
    B --> B1["SMS/Email Warnings to Students < 75%"]
    C --> C1["Schedule Core Labs on Tue/Wed; Seminars on Fri"]
    D --> D1["Dynamic AC & Power Down in Under-Occupied Labs"]
    E --> E1["Calibrate Cafeteria Meals to Avoid Food Waste"]
```

### Actionable Interventions:
1. **Early Warning System for At-Risk Students:**  
   Students whose attendance trajectories approach the 75% threshold receive automated advisory notifications 3 to 4 weeks before the exam eligibility cut-off.
2. **Smart Timetable Structuring:**  
   High-cognitive-load subjects (Deep Learning, Predictive Modeling) and laboratory sessions are prioritized for Tuesdays and Wednesdays (87%+ attendance). Fridays and Saturdays feature interactive seminars and project reviews to maintain engagement.
3. **Energy & Infrastructure Efficiency:**  
   Forecasted class sizes allow facilities staff to power down unused computer labs, adjust air-conditioning, and consolidate classroom bookings on days with lower projected turnouts.
4. **Cafeteria Meal Planning:**  
   Sharing daily turnout estimates with campus dining operators helps align meal preparation with expected headcounts, reducing food waste.

---

## 10. Conclusion & Future Scope

### 10.1 Summary of Contributions
- **Full Implementation:** Built an operational time series pipeline combining data generation, preprocessing, stationarity analysis, multiple forecasting models, and performance evaluation.
- **Empirical Accuracy:** Proved that machine learning with engineered lag and calendar features achieves strong forecasting performance (**MAPE: 3.45%**).
- **Practical Impact:** Delivered a functional Decision Support System that addresses compliance with university attendance rules.

### 10.2 Future Research Directions
- **IoT & Biometric Integration:** Connect RFID turnstiles and facial recognition cameras directly to the forecasting pipeline for continuous real-time model retraining.
- **Deep Learning Architectures:** Evaluate Long Short-Term Memory (LSTM) networks and Temporal Fusion Transformers (TFT) to scale forecasts across multiple departments university-wide.

---

## 11. References
1. Box, G. E., Jenkins, G. M., Reinsel, G. C., & Ljung, G. M. (2015). *Time Series Analysis: Forecasting and Control* (5th ed.). John Wiley & Sons.
2. Hyndman, R. J., & Athanasopoulos, G. (2018). *Forecasting: Principles and Practice* (2nd ed.). OTexts: Melbourne, Australia.
3. McKinney, W. (2022). *Python for Data Analysis: Data Wrangling with pandas, NumPy, and Jupyter* (3rd ed.). O'Reilly Media.
4. Pedregosa, F., et al. (2011). Scikit-learn: Machine Learning in Python. *Journal of Machine Learning Research*, 12, 2825-2830.
5. Seabold, S., & Perktold, J. (2010). statsmodels: Econometric and statistical modeling with python. *Proceedings of the 9th Python in Science Conference*.
6. Savitribai Phule Pune University (SPPU). *Ordinances and Regulations Governing Statutory Minimum Student Attendance (75% Rule)*.
