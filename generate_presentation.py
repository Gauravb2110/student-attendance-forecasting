"""
Generate Professional Academic PowerPoint Presentation
Project: Smart Student Attendance Forecasting System
Institution: Dr. D. Y. Patil Arts, Commerce & Science College, Pimpri
Roll No: 5 | Academic Year: 2026-27 | M.Sc. (Data Science) Sem-III
"""

import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE

def create_deck():
    prs = Presentation()
    # 16:9 widescreen layout
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    
    # Colors
    C_MAROON = RGBColor(140, 29, 34)    # College Maroon
    C_GOLD = RGBColor(212, 160, 23)     # Accent Gold
    C_DARK = RGBColor(33, 37, 41)       # Charcoal Body Text
    C_LIGHT_BG = RGBColor(248, 249, 250)# Light Gray background
    C_WHITE = RGBColor(255, 255, 255)   # Card White
    C_BLUE = RGBColor(24, 76, 120)      # Tech Navy
    C_MUTED = RGBColor(108, 117, 125)   # Subtitle Gray
    
    blank_layout = prs.slide_layouts[6]
    
    def add_header(slide, title_text, category_text="PREDICTIVE ANALYSIS THEORY | ACTIVITY 2"):
        # Header banner shape
        banner = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(1.15))
        banner.fill.solid()
        banner.fill.fore_color.rgb = C_MAROON
        banner.line.fill.background()
        
        # Gold accent stripe
        stripe = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(1.15), Inches(13.333), Inches(0.08))
        stripe.fill.solid()
        stripe.fill.fore_color.rgb = C_GOLD
        stripe.line.fill.background()
        
        # Header Category & Title Text
        txBox = slide.shapes.add_textbox(Inches(0.8), Inches(0.12), Inches(11.7), Inches(0.95))
        tf = txBox.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
        
        p0 = tf.paragraphs[0]
        p0.text = category_text.upper()
        p0.font.size = Pt(11)
        p0.font.bold = True
        p0.font.color.rgb = C_GOLD
        
        p1 = tf.add_paragraph()
        p1.text = title_text
        p1.font.size = Pt(22)
        p1.font.bold = True
        p1.font.color.rgb = C_WHITE
        
        # Footer text
        footer_box = slide.shapes.add_textbox(Inches(0.8), Inches(7.1), Inches(11.7), Inches(0.35))
        ftf = footer_box.text_frame
        ftf.word_wrap = True
        fp = ftf.paragraphs[0]
        fp.text = "Dr. D. Y. Patil Arts, Commerce & Science College, Pimpri | Department of Computer Science | Roll No: 5"
        fp.font.size = Pt(9.5)
        fp.font.color.rgb = C_MUTED
        
    def add_card(slide, left, top, width, height, fill_color=C_WHITE, border_color=RGBColor(220, 224, 230)):
        card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
        card.fill.solid()
        card.fill.fore_color.rgb = fill_color
        card.line.color.rgb = border_color
        card.line.width = Pt(1)
        return card

    # =========================================================================
    # SLIDE 1: TITLE SLIDE
    # =========================================================================
    slide1 = prs.slides.add_slide(blank_layout)
    bg1 = slide1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(7.5))
    bg1.fill.solid()
    bg1.fill.fore_color.rgb = C_MAROON
    bg1.line.fill.background()
    
    # White Content Card
    add_card(slide1, Inches(0.8), Inches(0.8), Inches(11.733), Inches(5.9), fill_color=C_WHITE)
    
    # Title Card Content
    t_box = slide1.shapes.add_textbox(Inches(1.2), Inches(1.1), Inches(10.9), Inches(5.3))
    tf1 = t_box.text_frame
    tf1.word_wrap = True
    
    p = tf1.paragraphs[0]
    p.text = "DR. D. Y. PATIL ARTS, COMMERCE & SCIENCE COLLEGE, PIMPRI"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = C_MAROON
    p.alignment = PP_ALIGN.CENTER
    
    p = tf1.add_paragraph()
    p.text = "DEPARTMENT OF COMPUTER SCIENCE | ACADEMIC YEAR 2026-27"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = C_GOLD
    p.alignment = PP_ALIGN.CENTER
    
    p = tf1.add_paragraph()
    p.text = "M.Sc. (Data Science) Semester - III | Activity 2"
    p.font.size = Pt(14)
    p.font.color.rgb = C_DARK
    p.alignment = PP_ALIGN.CENTER
    
    # Divider line
    div = slide1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(2.5), Inches(2.4), Inches(8.33), Inches(0.04))
    div.fill.solid()
    div.fill.fore_color.rgb = C_GOLD
    div.line.fill.background()
    
    p = tf1.add_paragraph()
    p.text = "\n"
    
    p = tf1.add_paragraph()
    p.text = "SMART STUDENT ATTENDANCE FORECASTING SYSTEM"
    p.font.size = Pt(28)
    p.font.bold = True
    p.font.color.rgb = C_MAROON
    p.alignment = PP_ALIGN.CENTER
    
    p = tf1.add_paragraph()
    p.text = "A Predictive Time Series Modeling & Decision Support Framework for Higher Education"
    p.font.size = Pt(14)
    p.font.italic = True
    p.font.color.rgb = C_MUTED
    p.alignment = PP_ALIGN.CENTER
    
    # Bottom Student & Faculty Metadata Box
    meta_box = slide1.shapes.add_textbox(Inches(1.5), Inches(4.5), Inches(10.3), Inches(1.8))
    mtf = meta_box.text_frame
    mtf.word_wrap = True
    
    p = mtf.paragraphs[0]
    p.text = "Submitted By:                                                                       Project Supervised & Evaluated By:"
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = C_DARK
    
    p = mtf.add_paragraph()
    p.text = "Student Name: M.Sc. Data Science Scholar                               Subject Faculty: Predictive Analysis Theory"
    p.font.size = Pt(12)
    p.font.color.rgb = C_DARK
    
    p = mtf.add_paragraph()
    p.text = "Roll Number:  05 (Project Allocation: Sr. No. 1)                       Project Coordinator & Principal / HOD (CS)"
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = C_MAROON
    
    p = mtf.add_paragraph()
    p.text = "Subject:      Predictive Analysis Theory                               Date of Submission: October 2026"
    p.font.size = Pt(11)
    p.font.color.rgb = C_MUTED

    # =========================================================================
    # SLIDE 2: PROBLEM STATEMENT & REAL-WORLD CONTEXT
    # =========================================================================
    slide2 = prs.slides.add_slide(blank_layout)
    add_header(slide2, "1. Real-World Case Study & Problem Statement")
    
    # Left Card: The Challenge
    add_card(slide2, Inches(0.8), Inches(1.5), Inches(5.6), Inches(5.3))
    tb2_left = slide2.shapes.add_textbox(Inches(1.0), Inches(1.7), Inches(5.2), Inches(4.9))
    tf2_l = tb2_left.text_frame
    tf2_l.word_wrap = True
    
    p = tf2_l.paragraphs[0]
    p.text = "The Real-World Academic Challenge"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = C_MAROON
    
    points_l = [
        ("Reactive Attendance Tracking: ", "Traditional biometric or register systems only document past absences without providing foresight into upcoming absenteeism trends."),
        ("University 75% Statutory Threshold: ", "Savitribai Phule Pune University (SPPU) and UGC guidelines strictly enforce 75% minimum attendance for exam eligibility. Late detection creates severe academic crises."),
        ("Resource Misallocation: ", "Lecture halls, high-performance computing labs, guest lecture scheduling, and canteen meal prep remain rigid because attendance fluctuates dynamically."),
        ("Multifactorial Variance: ", "Attendance is heavily driven by cyclical day-of-week dynamics, semester progression, exam calendars, and regional monsoon weather.")
    ]
    for title, desc in points_l:
        p = tf2_l.add_paragraph()
        p.text = f"- {title}"
        p.font.bold = True
        p.font.size = Pt(13)
        p.font.color.rgb = C_DARK
        p2 = tf2_l.add_paragraph()
        p2.text = f"   {desc}"
        p2.font.size = Pt(12)
        p2.font.color.rgb = C_MUTED
        
    # Right Card: The Predictive Solution
    add_card(slide2, Inches(6.8), Inches(1.5), Inches(5.7), Inches(5.3))
    tb2_right = slide2.shapes.add_textbox(Inches(7.0), Inches(1.7), Inches(5.3), Inches(4.9))
    tf2_r = tb2_right.text_frame
    tf2_r.word_wrap = True
    
    p = tf2_r.paragraphs[0]
    p.text = "Proposed Smart Predictive Solution"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = C_BLUE
    
    points_r = [
        ("Automated Time Series Pipeline: ", "Converts historical attendance logs into sequential time series with rigorous stationarity and seasonal decomposition."),
        ("Multi-Model Predictive Benchmarking: ", "Evaluates statistical smoothing (Holt-Winters), stochastic ARIMA/SARIMA, and modern supervised Random Forest regressors."),
        ("30-Day Forward Forecast Horizon: ", "Generates continuous daily student headcount and percentage forecasts equipped with 95% confidence intervals."),
        ("Proactive Defaulter Prevention: ", "Empowers department coordinators and mentors to trigger proactive interventions before students breach the 75% bar.")
    ]
    for title, desc in points_r:
        p = tf2_r.add_paragraph()
        p.text = f"- {title}"
        p.font.bold = True
        p.font.size = Pt(13)
        p.font.color.rgb = C_DARK
        p2 = tf2_r.add_paragraph()
        p2.text = f"   {desc}"
        p2.font.size = Pt(12)
        p2.font.color.rgb = C_MUTED

    # =========================================================================
    # SLIDE 3: OBJECTIVES & METHODOLOGICAL PIPELINE
    # =========================================================================
    slide3 = prs.slides.add_slide(blank_layout)
    add_header(slide3, "2. Project Objectives & System Workflow")
    
    # 4 Workflow Step Cards
    steps = [
        ("Phase 1: Ingestion & Feature Engineering", 
         "Gather 240 instructional days of M.Sc. Data Science attendance records; construct calendar indices, exam period indicators, and lagged features.",
         C_MAROON),
        ("Phase 2: Exploratory & Statistical EDA", 
         "Perform Augmented Dickey-Fuller (ADF) test, STL seasonal decomposition (6-day cycle), and autocorrelation analysis (ACF/PACF).",
         C_BLUE),
        ("Phase 3: Model Training & Evaluation", 
         "Fit Seasonal Naive, Holt-Winters, SARIMA(1,0,1)(1,1,1)[6], and Random Forest. Benchmark via MAE, RMSE, MAPE, and R².",
         C_GOLD),
        ("Phase 4: Operational Forecast & Alerts", 
         "Deploy best model for 30-day out-of-sample forward attendance projections with 95% confidence intervals and automated <75% warnings.",
         RGBColor(40, 167, 69))
    ]
    
    for i, (title, text, color) in enumerate(steps):
        left_pos = Inches(0.8 + i * 2.95)
        card = add_card(slide3, left_pos, Inches(1.5), Inches(2.8), Inches(5.3))
        
        # Color bar top
        cbar = slide3.shapes.add_shape(MSO_SHAPE.RECTANGLE, left_pos, Inches(1.5), Inches(2.8), Inches(0.12))
        cbar.fill.solid()
        cbar.fill.fore_color.rgb = color
        cbar.line.fill.background()
        
        tb = slide3.shapes.add_textbox(left_pos + Inches(0.15), Inches(1.8), Inches(2.5), Inches(4.8))
        tf = tb.text_frame
        tf.word_wrap = True
        
        p = tf.paragraphs[0]
        p.text = f"STEP 0{i+1}"
        p.font.size = Pt(12)
        p.font.bold = True
        p.font.color.rgb = color
        
        p = tf.add_paragraph()
        p.text = title
        p.font.size = Pt(14)
        p.font.bold = True
        p.font.color.rgb = C_DARK
        
        p = tf.add_paragraph()
        p.text = f"\n{text}"
        p.font.size = Pt(12)
        p.font.color.rgb = C_MUTED

    # =========================================================================
    # SLIDE 4: DATASET DESCRIPTION & SUMMARY METRICS
    # =========================================================================
    slide4 = prs.slides.add_slide(blank_layout)
    add_header(slide4, "3. Case Study Dataset Architecture & Attributes")
    
    # Left: Attributes Table
    add_card(slide4, Inches(0.8), Inches(1.5), Inches(6.0), Inches(5.3))
    tb4_l = slide4.shapes.add_textbox(Inches(1.0), Inches(1.7), Inches(5.6), Inches(5.0))
    tf4_l = tb4_l.text_frame
    tf4_l.word_wrap = True
    
    p = tf4_l.paragraphs[0]
    p.text = "Dataset Specification (M.Sc. Data Science)"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = C_MAROON
    
    features = [
        ("Cohort Size: ", "60 Enrolled Students (Classroom Batch)"),
        ("Date Range: ", "July 1, 2025 to May 6, 2026 (2 Semesters)"),
        ("Total Records: ", "240 Valid Instructional Working Days"),
        ("Sampling Frequency: ", "Daily (Mon to Sat, Sundays/Holidays excluded)"),
        ("Target Variable: ", "Attendance_Percentage (%) & Present_Count"),
        ("Exogenous Signals: ", "DayOfWeek, Is_Exam_Period, Assignment_Deadline, Weather_Condition")
    ]
    for name, val in features:
        p = tf4_l.add_paragraph()
        p.text = f"- {name}"
        p.font.bold = True
        p.font.size = Pt(13)
        p.font.color.rgb = C_DARK
        p2 = tf4_l.add_paragraph()
        p2.text = f"   {val}"
        p2.font.size = Pt(12)
        p2.font.color.rgb = C_MUTED
        
    # Right: Summary Statistics Card
    add_card(slide4, Inches(7.1), Inches(1.5), Inches(5.4), Inches(5.3))
    tb4_r = slide4.shapes.add_textbox(Inches(7.3), Inches(1.7), Inches(5.0), Inches(5.0))
    tf4_r = tb4_r.text_frame
    tf4_r.word_wrap = True
    
    p = tf4_r.paragraphs[0]
    p.text = "Descriptive Statistical Parameters"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = C_BLUE
    
    stats_data = [
        ("Mean Attendance Rate: ", "84.01% (~50.4 students present)"),
        ("Standard Deviation: ", "7.51% (Consistent attendance dispersion)"),
        ("Median Attendance: ", "83.33% (Half class >= 50 students)"),
        ("Minimum Recorded: ", "56.67% (Severe monsoon flood day)"),
        ("Maximum Recorded: ", "98.33% (End-term examination day)"),
        ("Interquartile Range (IQR): ", "8.33% (Normal operational band)"),
        ("Skewness & Kurtosis: ", "-0.40 (Slight left skew) | 0.77 (Platykurtic)")
    ]
    for s_name, s_val in stats_data:
        p = tf4_r.add_paragraph()
        p.text = f"- {s_name}"
        p.font.bold = True
        p.font.size = Pt(12.5)
        p.font.color.rgb = C_DARK
        p2 = tf4_r.add_paragraph()
        p2.text = f"   {s_val}"
        p2.font.size = Pt(11.5)
        p2.font.color.rgb = C_MUTED

    # =========================================================================
    # SLIDE 5: EXPLORATORY DATA ANALYSIS - DAY-OF-WEEK PATTERNS
    # =========================================================================
    slide5 = prs.slides.add_slide(blank_layout)
    add_header(slide5, "4. Exploratory Data Analysis: Weekly Rhythms & Factors")
    
    # Left: Embed Day-of-Week chart
    dow_img_path = os.path.abspath("charts/fig_day_of_week_distribution.png")
    if os.path.exists(dow_img_path):
        slide5.shapes.add_picture(dow_img_path, Inches(0.8), Inches(1.5), Inches(6.8), Inches(5.3))
        
    # Right Card: Insights
    add_card(slide5, Inches(7.8), Inches(1.5), Inches(4.7), Inches(5.3))
    tb5 = slide5.shapes.add_textbox(Inches(8.0), Inches(1.7), Inches(4.3), Inches(4.9))
    tf5 = tb5.text_frame
    tf5.word_wrap = True
    
    p = tf5.paragraphs[0]
    p.text = "Key Behavioral Insights"
    p.font.size = Pt(17)
    p.font.bold = True
    p.font.color.rgb = C_MAROON
    
    insights = [
        ("Tuesday/Wednesday Peak: ", "Highest average attendance at 87.5% due to major core theory and practical lab slots."),
        ("Friday & Saturday Drop: ", "Attendance drops to 78.4% and 76.2% respectively due to early travel and project self-study days."),
        ("Exam Surges (+12% to +14%): ", "Attendance approaches 95-98% during internal assessments and final semester exams."),
        ("Weather Sensitivity: ", "Heavy Pune monsoon rainfall in July/August reduces attendance by 8-18% on specific water-logging days.")
    ]
    for in_title, in_desc in insights:
        p = tf5.add_paragraph()
        p.text = f"- {in_title}"
        p.font.bold = True
        p.font.size = Pt(12.5)
        p.font.color.rgb = C_DARK
        p2 = tf5.add_paragraph()
        p2.text = f"   {in_desc}"
        p2.font.size = Pt(11.5)
        p2.font.color.rgb = C_MUTED

    # =========================================================================
    # SLIDE 6: TIME SERIES DECOMPOSITION & STATIONARITY
    # =========================================================================
    slide6 = prs.slides.add_slide(blank_layout)
    add_header(slide6, "5. Time Series Decomposition & Stationarity Test")
    
    # Left: Embed Decomposition chart
    decomp_img_path = os.path.abspath("charts/fig1_eda_and_decomposition.png")
    if os.path.exists(decomp_img_path):
        slide6.shapes.add_picture(decomp_img_path, Inches(0.8), Inches(1.5), Inches(7.0), Inches(5.3))
        
    # Right Card: Stationarity & Decomposition Analysis
    add_card(slide6, Inches(8.0), Inches(1.5), Inches(4.5), Inches(5.3))
    tb6 = slide6.shapes.add_textbox(Inches(8.2), Inches(1.7), Inches(4.1), Inches(4.9))
    tf6 = tb6.text_frame
    tf6.word_wrap = True
    
    p = tf6.paragraphs[0]
    p.text = "Stationarity & ADF Test"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = C_BLUE
    
    adf_points = [
        ("ADF Statistic: ", "-3.1676"),
        ("p-value: ", "0.0219 (p < 0.05)"),
        ("Null Hypothesis (H0): ", "Rejected"),
        ("Conclusion: ", "Series is Stationary at 95% confidence level!"),
        ("Seasonal Periodicity: ", "Strict 6-day academic cycle (Mon-Sat)"),
        ("Trend Behavior: ", "Smooth cyclical semester curvature without explosive long-term drift.")
    ]
    for k, v in adf_points:
        p = tf6.add_paragraph()
        p.text = f"- {k} {v}"
        p.font.size = Pt(12)
        p.font.color.rgb = C_DARK

    # =========================================================================
    # SLIDE 7: PREDICTIVE MODELING ARCHITECTURES
    # =========================================================================
    slide7 = prs.slides.add_slide(blank_layout)
    add_header(slide7, "6. Predictive Modeling Methodology & Implementations")
    
    models_info = [
        ("Model 1: Seasonal Naive",
         "Baseline benchmark using Lag-6 persistence:\n\n" +
         "  Y_hat(t) = Y(t - 6)\n\n" +
         "Serves as the empirical baseline: assumes next Monday resembles previous Monday.",
         C_MUTED),
        ("Model 2: Holt-Winters (Triple ES)",
         "Captures both level, additive trend, and 6-day additive seasonality:\n\n" +
         "  L_t = a(Y_t - S_{t-m}) + (1-a)(L_{t-1} + b_{t-1})\n" +
         "  b_t = b(L_t - L_{t-1}) + (1-b)b_{t-1}\n" +
         "  S_t = g(Y_t - L_t) + (1-g)S_{t-m}",
         C_GOLD),
        ("Model 3: SARIMA(1,0,1)(1,1,1)[6]",
         "Seasonal AutoRegressive Integrated Moving Average:\n\n" +
         "  phi(B) Phi(B^6) (1-B^6) Y_t = theta(B) Theta(B^6) epsilon_t\n\n" +
         "Provides probabilistic confidence intervals for future risk management.",
         C_MAROON),
        ("Model 4: Random Forest Regressor",
         "Supervised machine learning ensemble:\n\n" +
         "- 100 Decision Trees with max depth 6\n" +
         "- Lags: Lag-1, Lag-2, Lag-6\n" +
         "- Rolling Statistics: 6-day rolling mean\n" +
         "- Exogenous: Exam period, deadline, DOW",
         C_BLUE)
    ]
    
    for i, (m_title, m_desc, m_color) in enumerate(models_info):
        left_pos = Inches(0.8 + i * 2.95)
        add_card(slide7, left_pos, Inches(1.5), Inches(2.8), Inches(5.3))
        
        cbar = slide7.shapes.add_shape(MSO_SHAPE.RECTANGLE, left_pos, Inches(1.5), Inches(2.8), Inches(0.12))
        cbar.fill.solid()
        cbar.fill.fore_color.rgb = m_color
        cbar.line.fill.background()
        
        tb = slide7.shapes.add_textbox(left_pos + Inches(0.15), Inches(1.8), Inches(2.5), Inches(4.8))
        tf = tb.text_frame
        tf.word_wrap = True
        
        p = tf.paragraphs[0]
        p.text = m_title
        p.font.size = Pt(14)
        p.font.bold = True
        p.font.color.rgb = m_color
        
        p = tf.add_paragraph()
        p.text = f"\n{m_desc}"
        p.font.size = Pt(11.5)
        p.font.color.rgb = C_DARK

    # =========================================================================
    # SLIDE 8: MODEL EVALUATION & PERFORMANCE BENCHMARK
    # =========================================================================
    slide8 = prs.slides.add_slide(blank_layout)
    add_header(slide8, "7. Model Evaluation & Performance Benchmark")
    
    # Left: Embed Comparison chart
    comp_img_path = os.path.abspath("charts/fig3_model_evaluation_comparison.png")
    if os.path.exists(comp_img_path):
        slide8.shapes.add_picture(comp_img_path, Inches(0.8), Inches(1.5), Inches(7.2), Inches(4.0))
        
    # Table below the chart or on right
    # Let's put a high contrast table on the right
    table_card = add_card(slide8, Inches(8.2), Inches(1.5), Inches(4.3), Inches(5.3))
    tb_m = slide8.shapes.add_textbox(Inches(8.4), Inches(1.7), Inches(3.9), Inches(4.9))
    tf_m = tb_m.text_frame
    tf_m.word_wrap = True
    
    p = tf_m.paragraphs[0]
    p.text = "Model Evaluation Matrix"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = C_MAROON
    
    table_rows = [
        ("Random Forest (ML)", "MAE: 2.92%\nRMSE: 3.69%\nMAPE: 3.45%\nR²: 0.81 (Best Fit)", C_BLUE),
        ("Seasonal Naive", "MAE: 6.34%\nRMSE: 8.60%\nMAPE: 7.34%", C_MUTED),
        ("SARIMA(1,0,1)(1,1,1)[6]", "MAE: 7.75%\nRMSE: 8.97%\nMAPE: 9.03%", C_MAROON),
        ("Holt-Winters (Add)", "MAE: 7.82%\nRMSE: 9.08%\nMAPE: 9.05%", C_GOLD)
    ]
    for mname, mscore, mcolor in table_rows:
        p = tf_m.add_paragraph()
        p.text = f"- {mname}"
        p.font.size = Pt(13)
        p.font.bold = True
        p.font.color.rgb = mcolor
        p2 = tf_m.add_paragraph()
        p2.text = f"   {mscore}"
        p2.font.size = Pt(11)
        p2.font.color.rgb = C_DARK
        
    # Bottom Note
    nb = slide8.shapes.add_textbox(Inches(0.8), Inches(5.7), Inches(7.2), Inches(1.1))
    ntf = nb.text_frame
    ntf.word_wrap = True
    np_p = ntf.paragraphs[0]
    np_p.text = "Analysis: Random Forest achieves superior accuracy (3.45% MAPE) by leveraging non-linear calendar indicators, while SARIMA offers the most robust theoretical framework for stochastic confidence intervals."
    np_p.font.size = Pt(11.5)
    np_p.font.italic = True
    np_p.font.color.rgb = C_MUTED

    # =========================================================================
    # SLIDE 9: 30-DAY OPERATIONAL FORECAST & CONFIDENCE INTERVALS
    # =========================================================================
    slide9 = prs.slides.add_slide(blank_layout)
    add_header(slide9, "8. 30-Day Operational Forecast & Uncertainty Bands")
    
    # Left: Embed Forecast chart
    future_img_path = os.path.abspath("charts/fig4_future_30day_forecast.png")
    if os.path.exists(future_img_path):
        slide9.shapes.add_picture(future_img_path, Inches(0.8), Inches(1.5), Inches(7.2), Inches(5.3))
        
    # Right: Operational Forecast Details
    add_card(slide9, Inches(8.2), Inches(1.5), Inches(4.3), Inches(5.3))
    tb9 = slide9.shapes.add_textbox(Inches(8.4), Inches(1.7), Inches(3.9), Inches(4.9))
    tf9 = tb9.text_frame
    tf9.word_wrap = True
    
    p = tf9.paragraphs[0]
    p.text = "Operational Insights"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = C_MAROON
    
    f_points = [
        ("Horizon: ", "Next 30 Academic Instructional Days"),
        ("Predicted Range: ", "74.8% to 88.5% daily attendance"),
        ("Average Headcount: ", "~48 to 53 students attending daily"),
        ("Risk Threshold: ", "Red dashed line indicates statutory 75% limit"),
        ("Early Warning: ", "2 specific upcoming Saturday slots are flagged near the 75% margin, allowing advance mentor intervention.")
    ]
    for f_k, f_v in f_points:
        p = tf9.add_paragraph()
        p.text = f"- {f_k}"
        p.font.bold = True
        p.font.size = Pt(12.5)
        p.font.color.rgb = C_DARK
        p2 = tf9.add_paragraph()
        p2.text = f"   {f_v}"
        p2.font.size = Pt(11.5)
        p2.font.color.rgb = C_MUTED

    # =========================================================================
    # SLIDE 10: MODEL RESIDUAL DIAGNOSTICS & VALIDATION
    # =========================================================================
    slide10 = prs.slides.add_slide(blank_layout)
    add_header(slide10, "9. Model Residual Diagnostics & Statistical Validation")
    
    resid_img_path = os.path.abspath("charts/fig5_residuals_diagnostics.png")
    if os.path.exists(resid_img_path):
        slide10.shapes.add_picture(resid_img_path, Inches(0.8), Inches(1.5), Inches(7.2), Inches(5.3))
        
    add_card(slide10, Inches(8.2), Inches(1.5), Inches(4.3), Inches(5.3))
    tb10 = slide10.shapes.add_textbox(Inches(8.4), Inches(1.7), Inches(3.9), Inches(4.9))
    tf10 = tb10.text_frame
    tf10.word_wrap = True
    
    p = tf10.paragraphs[0]
    p.text = "Diagnostic Checks"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = C_BLUE
    
    diag_points = [
        ("Standardized Residuals: ", "Display constant variance (homoscedasticity) with no residual drift over time."),
        ("Histogram & KDE: ", "Resembles a bell-shaped Gaussian distribution centered symmetrically around 0."),
        ("Normal Q-Q Plot: ", "Data quantiles align along the 45-degree theoretical normal line."),
        ("Residual ACF: ", "All autocorrelation lags fall strictly within the 95% Bartlett confidence bounds (white noise confirmed).")
    ]
    for d_k, d_v in diag_points:
        p = tf10.add_paragraph()
        p.text = f"- {d_k}"
        p.font.bold = True
        p.font.size = Pt(12)
        p.font.color.rgb = C_DARK
        p2 = tf10.add_paragraph()
        p2.text = f"   {d_v}"
        p2.font.size = Pt(11)
        p2.font.color.rgb = C_MUTED

    # =========================================================================
    # SLIDE 11: ADMINISTRATIVE DECISION SUPPORT SYSTEM (DSS)
    # =========================================================================
    slide11 = prs.slides.add_slide(blank_layout)
    add_header(slide11, "10. Institutional Decision Support & Recommendations")
    
    dss_boxes = [
        ("1. Early Warning & Defaulter Mitigation",
         "Automatically flag students whose individual trajectories predict a dip below 75% at semester end. Enable automated SMS/email alerts to parents and mentors weeks in advance.",
         C_MAROON),
        ("2. Smart Dynamic Timetable Scheduling",
         "Schedule conceptually intensive algorithms, high-stakes guest lectures, and practical coding labs on peak attendance days (Tuesdays/Wednesdays). Avoid critical milestones on Saturdays.",
         C_BLUE),
        ("3. Resource & Energy Optimization",
         "Integrate predictions with college building management systems (BMS) to dynamically allocate classroom sizes, modulate air-conditioning power, and reduce campus energy waste.",
         C_GOLD),
        ("4. Smart Canteen & Transport Planning",
         "Feed forecasted daily headcount directly to the college canteen and campus bus routes, preventing food wastage and optimizing transportation schedules.",
         RGBColor(40, 167, 69))
    ]
    
    for i, (d_title, d_text, d_color) in enumerate(dss_boxes):
        col = i % 2
        row = i // 2
        left = Inches(0.8 + col * 5.95)
        top = Inches(1.5 + row * 2.7)
        
        add_card(slide11, left, top, Inches(5.8), Inches(2.5))
        
        cbar = slide11.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, Inches(5.8), Inches(0.08))
        cbar.fill.solid()
        cbar.fill.fore_color.rgb = d_color
        cbar.line.fill.background()
        
        tb = slide11.shapes.add_textbox(left + Inches(0.2), top + Inches(0.15), Inches(5.4), Inches(2.2))
        tf = tb.text_frame
        tf.word_wrap = True
        
        p = tf.paragraphs[0]
        p.text = d_title
        p.font.size = Pt(15)
        p.font.bold = True
        p.font.color.rgb = d_color
        
        p = tf.add_paragraph()
        p.text = f"\n{d_text}"
        p.font.size = Pt(12)
        p.font.color.rgb = C_DARK

    # =========================================================================
    # SLIDE 12: CONCLUSION, REFERENCES & ACKNOWLEDGEMENT
    # =========================================================================
    slide12 = prs.slides.add_slide(blank_layout)
    add_header(slide12, "11. Conclusion, References & Acknowledgements")
    
    # Left Card: Summary & Future Scope
    add_card(slide12, Inches(0.8), Inches(1.5), Inches(5.7), Inches(5.3))
    tb12_l = slide12.shapes.add_textbox(Inches(1.0), Inches(1.7), Inches(5.3), Inches(4.9))
    tf12_l = tb12_l.text_frame
    tf12_l.word_wrap = True
    
    p = tf12_l.paragraphs[0]
    p.text = "Summary of Contributions"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = C_MAROON
    
    summary_pts = [
        ("End-to-End Pipeline: ", "Successfully established a reproducible time series forecasting system for student attendance."),
        ("Empirical Validation: ", "Demonstrated that machine learning models incorporating calendar & lag features achieve an outstanding 3.45% MAPE."),
        ("Future Scope: ", "Integration with RFID/Facial Biometric gates and deep learning architectures (LSTM/Temporal Fusion Transformers).")
    ]
    for s_k, s_v in summary_pts:
        p = tf12_l.add_paragraph()
        p.text = f"- {s_k}"
        p.font.bold = True
        p.font.size = Pt(12.5)
        p.font.color.rgb = C_DARK
        p2 = tf12_l.add_paragraph()
        p2.text = f"   {s_v}"
        p2.font.size = Pt(11.5)
        p2.font.color.rgb = C_MUTED
        
    # Right Card: References & Acknowledgement
    add_card(slide12, Inches(6.8), Inches(1.5), Inches(5.7), Inches(5.3))
    tb12_r = slide12.shapes.add_textbox(Inches(7.0), Inches(1.7), Inches(5.3), Inches(4.9))
    tf12_r = tb12_r.text_frame
    tf12_r.word_wrap = True
    
    p = tf12_r.paragraphs[0]
    p.text = "Academic References"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = C_BLUE
    
    refs = [
        "1. Box, G. E., Jenkins, G. M., & Reinsel, G. C. (2015). Time Series Analysis: Forecasting and Control. John Wiley & Sons.",
        "2. Hyndman, R. J., & Athanasopoulos, G. (2018). Forecasting: Principles and Practice. OTexts.",
        "3. McKinney, W. (2022). Python for Data Analysis. O'Reilly Media.",
        "4. Savitribai Phule Pune University (SPPU) Examination Ordinances on Statutory Attendance (75% Rule)."
    ]
    for r in refs:
        p = tf12_r.add_paragraph()
        p.text = r
        p.font.size = Pt(11)
        p.font.color.rgb = C_DARK
        
    p = tf12_r.add_paragraph()
    p.text = "\nAcknowledgements"
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = C_MAROON
    
    p = tf12_r.add_paragraph()
    p.text = "Sincere gratitude to the Subject Faculty, Project Coordinator, and Principal & Head of Department of Computer Science, Dr. D. Y. Patil Arts, Commerce & Science College, Pimpri, for their academic guidance."
    p.font.size = Pt(11.5)
    p.font.color.rgb = C_MUTED
    
    output_pptx = "Smart_Student_Attendance_Forecasting_Presentation.pptx"
    prs.save(output_pptx)
    print(f"Presentation generated successfully: {output_pptx}")

if __name__ == '__main__':
    create_deck()
