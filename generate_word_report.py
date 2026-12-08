"""
Generate Academic Project Documentation in Microsoft Word (.docx)
Project: Smart Student Attendance Forecasting System
Institution: Dr. D. Y. Patil Arts, Commerce & Science College, Pimpri
Roll No: 5 | Academic Year: 2026-27 | M.Sc. (Data Science) Sem-III
"""

import os
import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

def set_cell_background(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), fill_hex)
    tcPr.append(shd)

def create_report():
    doc = Document()
    
    # Page setup - 1 inch margins
    sections = doc.sections
    for section in sections:
        section.top_margin = Inches(1)
        section.bottom_margin = Inches(1)
        section.left_margin = Inches(1)
        section.right_margin = Inches(1)
        
    C_MAROON = RGBColor(140, 29, 34)
    C_GOLD = RGBColor(180, 130, 20)
    C_DARK = RGBColor(40, 40, 40)
    
    # -------------------------------------------------------------
    # COVER / HEADER
    # -------------------------------------------------------------
    p_inst = doc.add_paragraph()
    p_inst.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run_inst = p_inst.add_run("DR. D. Y. PATIL ARTS, COMMERCE & SCIENCE COLLEGE, PIMPRI\n")
    run_inst.bold = True
    run_inst.font.size = Pt(16)
    run_inst.font.color.rgb = C_MAROON
    
    run_dept = p_inst.add_run("DEPARTMENT OF COMPUTER SCIENCE\nACADEMIC YEAR 2026-27\n")
    run_dept.bold = True
    run_dept.font.size = Pt(13)
    run_dept.font.color.rgb = C_GOLD
    
    run_prog = p_inst.add_run("M.Sc. (Data Science) Semester - III | Activity 2\nSubject: Predictive Analysis Theory\n")
    run_prog.font.size = Pt(12)
    run_prog.font.color.rgb = C_DARK
    
    # Horizontal rule
    p_line = doc.add_paragraph()
    p_line.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_line = p_line.add_run("—" * 45)
    r_line.font.color.rgb = C_GOLD
    r_line.bold = True
    
    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_t1 = p_title.add_run("MINI PROJECT DOCUMENTATION REPORT\n")
    r_t1.bold = True
    r_t1.font.size = Pt(14)
    r_t1.font.color.rgb = C_DARK
    
    r_t2 = p_title.add_run("SMART STUDENT ATTENDANCE FORECASTING SYSTEM\n")
    r_t2.bold = True
    r_t2.font.size = Pt(20)
    r_t2.font.color.rgb = C_MAROON
    
    r_t3 = p_title.add_run("A Time Series Predictive Analysis and Decision Support Case Study\n")
    r_t3.italic = True
    r_t3.font.size = Pt(12)
    r_t3.font.color.rgb = RGBColor(100, 100, 100)
    
    # Metadata Table
    table_meta = doc.add_table(rows=4, cols=2)
    table_meta.alignment = WD_TABLE_ALIGNMENT.CENTER
    meta_info = [
        ("Candidate Roll No.:", "05 (Assigned Sr. No. 1: Smart Student Attendance Forecasting System)"),
        ("Student Name:", "M.Sc. Data Science Scholar"),
        ("Course / Subject:", "Predictive Analysis Theory (Theory Activity 2)"),
        ("Academic Mentors:", "Subject Faculty, Project Coordinator, Principal & HOD (CS)")
    ]
    for i, (k, v) in enumerate(meta_info):
        row = table_meta.rows[i]
        c0, c1 = row.cells[0], row.cells[1]
        c0.text = k
        c0.paragraphs[0].runs[0].bold = True
        c0.paragraphs[0].runs[0].font.size = Pt(10.5)
        set_cell_background(c0, "F5F5F5")
        
        c1.text = v
        c1.paragraphs[0].runs[0].font.size = Pt(10.5)
        c1.paragraphs[0].runs[0].font.color.rgb = C_DARK
        
    doc.add_page_break()
    
    # -------------------------------------------------------------
    # SECTION 1: PROBLEM STATEMENT
    # -------------------------------------------------------------
    h1 = doc.add_heading(level=1)
    r = h1.add_run("1. Problem Statement")
    r.font.color.rgb = C_MAROON
    
    p = doc.add_paragraph()
    p.add_run(
        "Student attendance in tertiary higher education is one of the most vital indicators of learner engagement, academic continuity, "
        "and institutional resource performance. Under statutory university guidelines (such as those prescribed by Savitribai Phule Pune "
        "University and the University Grants Commission), students must maintain a mandatory minimum attendance of 75% across instructional "
        "sessions to be eligible for end-semester examinations.\n\n"
        "Traditional administrative approaches to attendance management are purely retrospective and descriptive: roll-call sheets or "
        "biometric logs record historical absences after the fact. By the time faculty identify chronic absentees at the end of the term, "
        "remedial intervention is often impossible. Furthermore, daily attendance fluctuates significantly due to day-of-week dynamics "
        "(e.g., Monday inertia, Friday/Saturday absenteeism), mid-semester examinations, project submission deadlines, and weather extremes "
        "(such as monsoon downpours in the Pune/Pimpri metropolitan corridor). This high volatility leads to operational friction in classroom "
        "allocation, computing laboratory utilization, and college dining facility management.\n\n"
        "Hence, there is a compelling need for a predictive, time-series-driven Smart Student Attendance Forecasting System capable of "
        "anticipating cohort attendance multiple weeks in advance, providing automated early warnings for vulnerable attendance thresholds, "
        "and enabling data-driven academic scheduling."
    )
    
    # -------------------------------------------------------------
    # SECTION 2: OBJECTIVES
    # -------------------------------------------------------------
    h2 = doc.add_heading(level=1)
    r = h2.add_run("2. Objectives of the Project")
    r.font.color.rgb = C_MAROON
    
    objectives = [
        "1. Construct a comprehensive and realistic daily time series dataset reflecting 240 instructional working days for the M.Sc. Data Science program.",
        "2. Conduct rigorous exploratory data analysis (EDA) to quantify seasonal rhythms, day-of-week attendance variances, and exogenous influences (exams, assignment deadlines, weather).",
        "3. Test empirical stationarity of the attendance series using the Augmented Dickey-Fuller (ADF) test and perform additive time series decomposition (trend, seasonality, residuals).",
        "4. Develop and evaluate multiple predictive modeling architectures, including Seasonal Naive Baseline, Holt-Winters Triple Exponential Smoothing, Seasonal ARIMA (SARIMA), and Supervised Machine Learning (Random Forest Regressor with lag and calendar features).",
        "5. Benchmark all models using standard statistical metrics: Mean Absolute Error (MAE), Root Mean Squared Error (RMSE), Mean Absolute Percentage Error (MAPE), and Coefficient of Determination (R²).",
        "6. Formulate a 30-day forward operational forecast equipped with 95% confidence intervals and an automated administrative alert system for days projected below the 75% attendance threshold."
    ]
    for obj in objectives:
        p = doc.add_paragraph()
        r_obj = p.add_run(obj)
        r_obj.font.size = Pt(11)
        
    # -------------------------------------------------------------
    # SECTION 3: DATASET DESCRIPTION
    # -------------------------------------------------------------
    h3 = doc.add_heading(level=1)
    r = h3.add_run("3. Dataset Description & Case Study Context")
    r.font.color.rgb = C_MAROON
    
    p = doc.add_paragraph()
    p.add_run(
        "The case study focuses on the Department of Computer Science at Dr. D. Y. Patil Arts, Commerce & Science College, Pimpri. "
        "The cohort under observation comprises 60 enrolled students in the M.Sc. (Data Science) program across the 2025-2026 / 2026-2027 "
        "academic cycles. The dataset encompasses 240 active instructional working days (excluding Sundays, declared university breaks, "
        "and festival vacations).\n"
    )
    
    # Dataset Table
    t_data = doc.add_table(rows=1, cols=3)
    t_data.alignment = WD_TABLE_ALIGNMENT.CENTER
    hdr = t_data.rows[0].cells
    hdr[0].text = "Feature Name"
    hdr[1].text = "Data Type"
    hdr[2].text = "Description & Academic Context"
    for cell in hdr:
        cell.paragraphs[0].runs[0].bold = True
        set_cell_background(cell, "8C1D22")
        cell.paragraphs[0].runs[0].font.color.rgb = RGBColor(255, 255, 255)
        
    schema_rows = [
        ("Date", "Datetime (YYYY-MM-DD)", "Sequential calendar date of instructional working day"),
        ("DayOfWeek", "Categorical / String", "Day of the week (Monday through Saturday)"),
        ("Enrolled_Students", "Integer", "Static cohort enrollment size (fixed at 60 students)"),
        ("Present_Count", "Integer", "Number of verified students attending instructional sessions"),
        ("Absent_Count", "Integer", "Complement headcount of absentees (60 - Present_Count)"),
        ("Attendance_Percentage", "Float (%)", "Continuous target metric: (Present_Count / 60) * 100"),
        ("Is_Exam_Period", "Binary (0/1)", "Indicator flag for internal assessments or end-semester tests"),
        ("Is_Assignment_Deadline", "Binary (0/1)", "Indicator flag for major project/lab assignment submission days"),
        ("Weather_Condition", "Categorical", "Meteorological status (Clear, Cloudy, Heavy Rain)")
    ]
    for f_name, f_type, f_desc in schema_rows:
        row = t_data.add_row().cells
        row[0].text = f_name
        row[0].paragraphs[0].runs[0].bold = True
        row[1].text = f_type
        row[2].text = f_desc
        for c in row:
            c.paragraphs[0].runs[0].font.size = Pt(10)
            
    doc.add_paragraph("\nSummary Descriptive Statistics:")
    
    # Descriptive Statistics Table
    t_stats = doc.add_table(rows=1, cols=2)
    t_stats.alignment = WD_TABLE_ALIGNMENT.CENTER
    h_s = t_stats.rows[0].cells
    h_s[0].text = "Statistical Parameter"
    h_s[1].text = "Observed Value (Attendance %)"
    for cell in h_s:
        cell.paragraphs[0].runs[0].bold = True
        set_cell_background(cell, "D4A017")
        cell.paragraphs[0].runs[0].font.color.rgb = RGBColor(255, 255, 255)
        
    stats_rows = [
        ("Observations Count", "240 Instructional Days"),
        ("Mean Attendance Rate", "84.01% (~50.4 students present)"),
        ("Standard Deviation", "7.51%"),
        ("Median Attendance", "83.33% (50 students)"),
        ("Interquartile Range (IQR)", "8.33% (78.33% to 86.67%)"),
        ("Minimum Attendance", "56.67% (34 students - extreme monsoon flood)"),
        ("Maximum Attendance", "98.33% (59 students - final semester examination)"),
        ("Skewness", "-0.40 (mild left skewness due to high exam participation)"),
        ("Kurtosis", "0.77 (platykurtic distribution around the median)")
    ]
    for p_name, p_val in stats_rows:
        row = t_stats.add_row().cells
        row[0].text = p_name
        row[1].text = p_val
        for c in row:
            c.paragraphs[0].runs[0].font.size = Pt(10)
            
    doc.add_page_break()
    
    # -------------------------------------------------------------
    # SECTION 4: METHODOLOGY & EXPLORATORY ANALYSIS
    # -------------------------------------------------------------
    h4 = doc.add_heading(level=1)
    r = h4.add_run("4. Methodology & Time Series Analysis")
    r.font.color.rgb = C_MAROON
    
    p = doc.add_paragraph()
    p.add_run(
        "4.1 Stationarity Testing (Augmented Dickey-Fuller Test)\n"
        "A critical prerequisite for autoregressive time series modeling (such as ARIMA) is testing for stationarity. "
        "The Augmented Dickey-Fuller (ADF) test formulates the hypotheses:\n"
        "  - Null Hypothesis (H0): The series contains a unit root and is non-stationary.\n"
        "  - Alternative Hypothesis (H1): The series is stationary.\n\n"
        "Execution of the ADF test yielded:\n"
        "  - ADF Test Statistic = -3.1676\n"
        "  - p-value = 0.0219\n"
        "  - Critical Value (5%) = -2.8737\n"
        "Since the test statistic (-3.1676) is strictly less than the 5% critical value (-2.8737) and the p-value (0.0219) is less than 0.05, "
        "we reject the null hypothesis. The student attendance time series is statistically stationary at the 95% confidence level."
    )
    
    # Embed Decomposition Image
    decomp_img = "charts/fig1_eda_and_decomposition.png"
    if os.path.exists(decomp_img):
        doc.add_paragraph("\nFigure 1: Seasonal-Trend Decomposition of Daily Attendance (Period = 6 Days)")
        doc.add_picture(decomp_img, width=Inches(6.2))
        
    p_decomp_exp = doc.add_paragraph()
    p_decomp_exp.add_run(
        "4.2 Seasonal-Trend Decomposition\n"
        "Using classical additive decomposition Y(t) = Trend(t) + Seasonal(t) + Residual(t) with a weekly instructional period m = 6 "
        "(representing Monday through Saturday):\n"
        "- Trend Component: Reflects smooth semester progression, showing slight attendance dips during mid-semester syllabus coverage "
        "and steep climbs towards internal assessments.\n"
        "- Seasonal Component: Uncovers persistent weekly cyclicality: Tuesday and Wednesday exhibit strong positive seasonal swings (+3.5% to +4.0%), "
        "while Friday (-4.5%) and Saturday (-7.0%) demonstrate pronounced structural drops.\n"
        "- Residual Component: Fluctuates symmetrically around zero, confirming that structural oscillations are well captured."
    )
    
    # Embed Day of week boxplot
    dow_img = "charts/fig_day_of_week_distribution.png"
    if os.path.exists(dow_img):
        doc.add_paragraph("\nFigure 2: Daily Attendance Percentage Distribution by Day of Week")
        doc.add_picture(dow_img, width=Inches(5.8))
        
    doc.add_page_break()
    
    # -------------------------------------------------------------
    # SECTION 5: IMPLEMENTATION & FORECASTING MODELS
    # -------------------------------------------------------------
    h5 = doc.add_heading(level=1)
    r = h5.add_run("5. Implementation & Predictive Modeling")
    r.font.color.rgb = C_MAROON
    
    p = doc.add_paragraph()
    p.add_run(
        "To rigorously forecast student attendance, four distinct predictive models spanning baseline heuristics, exponential smoothing, "
        "stochastic state-space modeling, and supervised machine learning were implemented in Python 3.11.\n"
    )
    
    models_doc = [
        ("5.1 Model 1: Seasonal Naive Baseline",
         "The Seasonal Naive benchmark assumes that the forecast for step t equals the actual observation from the corresponding day "
         "of the prior weekly cycle:\n"
         "  Y_hat(t) = Y(t - 6)\n"
         "This establishes a realistic baseline floor against which advanced mathematical models must be justified."),
         
        ("5.2 Model 2: Holt-Winters Triple Exponential Smoothing",
         "Holt-Winters exponential smoothing models level (L), additive trend (b), and additive seasonal variations (S) with periodicity m = 6:\n"
         "  Level:      L(t) = alpha * (Y(t) - S(t-m)) + (1 - alpha) * (L(t-1) + b(t-1))\n"
         "  Trend:      b(t) = beta * (L(t) - L(t-1)) + (1 - beta) * b(t-1)\n"
         "  Seasonal:   S(t) = gamma * (Y(t) - L(t)) + (1 - gamma) * S(t-m)\n"
         "Smoothing parameters (alpha, beta, gamma) were optimized via maximum likelihood estimation."),
         
        ("5.3 Model 3: Seasonal ARIMA (SARIMA)",
         "The SARIMA(p, d, q) x (P, D, Q)[s] model captures non-seasonal autoregression, seasonal autoregression, and moving average errors:\n"
         "  Phi_p(B) * Phi_P(B^s) * (1 - B)^d * (1 - B^s)^D * Y(t) = Theta_q(B) * Theta_Q(B^s) * epsilon(t)\n"
         "Configured as SARIMA(1, 0, 1) x (1, 1, 1)[6], this specification accounts for weekly seasonal differencing (D=1, s=6) and AR/MA components. "
         "Importantly, SARIMA delivers analytical prediction covariance matrices to produce 95% confidence intervals."),
         
        ("5.4 Model 4: Random Forest Regressor with Feature Engineering",
         "A non-linear machine learning ensemble was developed by transforming the sequential series into a supervised regression matrix:\n"
         "  Features = [Lag_1, Lag_2, Lag_6, Rolling_Mean_6, DayOfWeek, Month, Is_Exam_Period, Is_Assignment_Deadline]\n"
         "An ensemble of 100 decision trees (max_depth=6) was trained to exploit interactions between calendar indicators and historical attendance.")
    ]
    for m_t, m_body in models_doc:
        p_m = doc.add_paragraph()
        r_mt = p_m.add_run(f"{m_t}\n")
        r_mt.bold = True
        r_mt.font.size = Pt(11.5)
        p_m.add_run(m_body)
        
    doc.add_page_break()
    
    # -------------------------------------------------------------
    # SECTION 6: RESULTS & PERFORMANCE EVALUATION
    # -------------------------------------------------------------
    h6 = doc.add_heading(level=1)
    r = h6.add_run("6. Results & Model Evaluation")
    r.font.color.rgb = C_MAROON
    
    p = doc.add_paragraph()
    p.add_run(
        "The models were evaluated on an out-of-sample chronological test holdout (last 36 instructional days, representing 15% of the dataset). "
        "The comparative performance metrics are detailed below:\n"
    )
    
    # Evaluation Table
    t_eval = doc.add_table(rows=1, cols=5)
    t_eval.alignment = WD_TABLE_ALIGNMENT.CENTER
    h_e = t_eval.rows[0].cells
    h_e[0].text = "Forecasting Model"
    h_e[1].text = "MAE (%)"
    h_e[2].text = "RMSE (%)"
    h_e[3].text = "MAPE (%)"
    h_e[4].text = "R² Score"
    for cell in h_e:
        cell.paragraphs[0].runs[0].bold = True
        set_cell_background(cell, "8C1D22")
        cell.paragraphs[0].runs[0].font.color.rgb = RGBColor(255, 255, 255)
        
    eval_rows = [
        ("Random Forest (Supervised ML)", "2.915%", "3.694%", "3.45%", "0.806 (Best Fit)"),
        ("Seasonal Naive Baseline", "6.342%", "8.601%", "7.34%", "-0.050"),
        ("SARIMA(1,0,1)(1,1,1)[6]", "7.749%", "8.967%", "9.03%", "-0.141"),
        ("Holt-Winters (Triple ES)", "7.820%", "9.078%", "9.05%", "-0.169")
    ]
    for m_name, mae, rmse, mape, r2 in eval_rows:
        row = t_eval.add_row().cells
        row[0].text = m_name
        row[0].paragraphs[0].runs[0].bold = True
        row[1].text = mae
        row[2].text = rmse
        row[3].text = mape
        row[4].text = r2
        for c in row:
            c.paragraphs[0].runs[0].font.size = Pt(10)
            
    # Embed Model Comparison Chart
    comp_img = "charts/fig3_model_evaluation_comparison.png"
    if os.path.exists(comp_img):
        doc.add_paragraph("\nFigure 3: Out-of-Sample Holdout Forecasting Performance Comparison")
        doc.add_picture(comp_img, width=Inches(6.2))
        
    # Embed Future 30-Day Forecast
    future_img = "charts/fig4_future_30day_forecast.png"
    if os.path.exists(future_img):
        doc.add_paragraph("\nFigure 4: 30-Day Forward Forecast of Student Attendance with 95% Confidence Band")
        doc.add_picture(future_img, width=Inches(6.2))
        
    doc.add_page_break()
    
    # -------------------------------------------------------------
    # SECTION 7: DISCUSSION & DECISION SUPPORT SYSTEM
    # -------------------------------------------------------------
    h7 = doc.add_heading(level=1)
    r = h7.add_run("7. Discussion & Administrative Action Plan")
    r.font.color.rgb = C_MAROON
    
    p = doc.add_paragraph()
    p.add_run(
        "7.1 Analytical Findings\n"
        "The empirical findings reveal that student attendance is governed by robust cyclical periodicity combined with discrete calendar triggers. "
        "The Random Forest model attained an outstanding Mean Absolute Percentage Error (MAPE) of 3.45%, demonstrating the immense predictive power "
        "of incorporating exogenous exam and assignment flags into the time series framework. Meanwhile, SARIMA demonstrated the best ability "
        "to deliver statistically sound prediction bands (95% Confidence Intervals), which are critical for risk assessment.\n\n"
        "7.2 Decision Support System (DSS) Recommendations for College Administration:\n"
        "1. Proactive Defaulter Mitigation: The system flags days where attendance is predicted to dip near or below 75%. "
        "Academic mentors can issue early advisory notifications to borderline students 2-3 weeks ahead of exam eligibility freeze dates.\n"
        "2. Timetable Optimization: High-cognitive-load subjects (Machine Learning algorithms, Advanced Statistics) and mandatory lab practicals "
        "should be scheduled on Tuesdays and Wednesdays where attendance consistently peaks at 87-88%. Friday and Saturday timetables should feature "
        "collaborative project reviews or seminar presentations to counteract structural absenteeism.\n"
        "3. Facility & Canteen Demand Planning: Forecasted daily attendance headcounts (ranging between 45 and 58 students) can be shared with "
        "the campus cafeteria and lab supervisors, reducing food wastage and optimizing computing lab power consumption."
    )
    
    # Residuals Diagnostics Embed
    resid_img = "charts/fig5_residuals_diagnostics.png"
    if os.path.exists(resid_img):
        doc.add_paragraph("\nFigure 5: Residual Diagnostics & Normality Validation (SARIMA)")
        doc.add_picture(resid_img, width=Inches(5.8))
        
    # -------------------------------------------------------------
    # SECTION 8: CONCLUSION
    # -------------------------------------------------------------
    h8 = doc.add_heading(level=1)
    r = h8.add_run("8. Conclusion & Future Scope")
    r.font.color.rgb = C_MAROON
    
    p = doc.add_paragraph()
    p.add_run(
        "This project successfully developed an end-to-end Smart Student Attendance Forecasting System for the M.Sc. Data Science program "
        "at Dr. D. Y. Patil Arts, Commerce & Science College, Pimpri. By analyzing 240 instructional working days, confirming stationarity (ADF p=0.0219), "
        "and evaluating four distinct forecasting models, the system established that:\n"
        "1. Weekly seasonality (period = 6 days) is the predominant driver of daily attendance variation.\n"
        "2. Supervised machine learning with lag and calendar features achieves superior point-forecast accuracy (MAPE: 3.45%, R²: 0.81).\n"
        "3. SARIMA provides indispensable probabilistic upper and lower bounds for operational planning.\n\n"
        "Future Enhancements:\n"
        "- Real-Time Biometric Integration: Automated ingestion of RFID/facial recognition attendance logs directly into the forecasting pipeline.\n"
        "- Deep Learning Architectures: Implementation of Long Short-Term Memory (LSTM) networks and Temporal Fusion Transformers (TFT) "
        "for multi-cohort university-wide scaling."
    )
    
    # -------------------------------------------------------------
    # SECTION 9: REFERENCES
    # -------------------------------------------------------------
    h9 = doc.add_heading(level=1)
    r = h9.add_run("9. References")
    r.font.color.rgb = C_MAROON
    
    references = [
        "1. Box, G. E., Jenkins, G. M., Reinsel, G. C., & Ljung, G. M. (2015). Time Series Analysis: Forecasting and Control (5th ed.). John Wiley & Sons.",
        "2. Hyndman, R. J., & Athanasopoulos, G. (2018). Forecasting: Principles and Practice (2nd ed.). OTexts: Melbourne, Australia.",
        "3. McKinney, W. (2022). Python for Data Analysis: Data Wrangling with pandas, NumPy, and Jupyter (3rd ed.). O'Reilly Media.",
        "4. Seabold, S., & Perktold, J. (2010). statsmodels: Econometric and statistical modeling with python. In Proceedings of the 9th Python in Science Conference.",
        "5. Pedregosa, F., et al. (2011). Scikit-learn: Machine Learning in Python. Journal of Machine Learning Research, 12, 2825-2830.",
        "6. Savitribai Phule Pune University (SPPU) Examination Ordinances on Statutory Attendance (75% Minimum Criteria)."
    ]
    for ref in references:
        p = doc.add_paragraph()
        r_ref = p.add_run(ref)
        r_ref.font.size = Pt(10)
        
    output_docx = "Smart_Student_Attendance_Forecasting_Report.docx"
    doc.save(output_docx)
    print(f"Word Document Report generated successfully: {output_docx}")

if __name__ == '__main__':
    create_report()
