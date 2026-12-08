"""
Generate Realistic Academic Student Attendance Time Series Dataset
Case Study: Dr. D. Y. Patil Arts, Commerce & Science College, Pimpri
Department of Computer Science - M.Sc. (Data Science)
Academic Year: 2025-2026 / 2026-2027
Total Enrolled Students: 60
"""

import numpy as np
import pandas as pd
from datetime import datetime, timedelta

def generate_attendance_dataset(start_date="2025-07-01", total_days=310, seed=42):
    np.random.seed(seed)
    
    # Generate calendar days
    date_range = pd.date_range(start=start_date, periods=total_days, freq='D')
    
    records = []
    total_enrolled = 60
    
    # Base attendance rate is around 85% (~51 students out of 60)
    base_rate = 0.84
    
    current_date = pd.to_datetime(start_date)
    
    for dt in date_range:
        # Check day of week (0=Monday, 4=Friday, 5=Saturday, 6=Sunday)
        weekday = dt.weekday()
        
        # Filter out Sundays (College Closed)
        if weekday == 6:
            continue
            
        # 2nd and 4th Saturdays are holidays in many academic calendars;
        # let's consider Sunday and common festival breaks as non-instructional days
        is_holiday = False
        holiday_name = "None"
        
        # Specific academic calendar breaks
        # Ganesh Chaturthi Break (Sept 2025)
        if dt.month == 9 and 6 <= dt.day <= 10:
            is_holiday = True
            holiday_name = "Ganesh Festival"
        # Diwali Vacation (Oct/Nov 2025)
        elif (dt.month == 10 and dt.day >= 27) or (dt.month == 11 and dt.day <= 8):
            is_holiday = True
            holiday_name = "Diwali Vacation"
        # Winter Break / Semester Transition (Dec 2025)
        elif dt.month == 12 and 24 <= dt.day <= 31:
            is_holiday = True
            holiday_name = "Winter Break"
        # Republic Day
        elif dt.month == 1 and dt.day == 26:
            is_holiday = True
            holiday_name = "Republic Day"
        # Holi
        elif dt.month == 3 and dt.day in [13, 14]:
            is_holiday = True
            holiday_name = "Holi Holiday"
            
        if is_holiday:
            continue
            
        # Determine Academic Event Factors
        # Semester 1: July to November
        # Mid-term tests: September 20-25
        # Semester End Exams: November 15-25
        # Semester 2: January to April
        # Mid-term tests: March 1-6
        # Semester End Exams: April 20-30
        
        is_exam_week = 0
        if (dt.month == 9 and 20 <= dt.day <= 25) or (dt.month == 3 and 1 <= dt.day <= 6):
            is_exam_week = 1  # Internal Assessment / Mid-term (High attendance)
        elif (dt.month == 11 and 15 <= dt.day <= 25) or (dt.month == 4 and 20 <= dt.day <= 30):
            is_exam_week = 2  # Semester End Exam (Near 100% attendance)
            
        # Assignment Submission Deadline (Spike in attendance)
        is_assignment_due = 1 if dt.day in [15, 28] and weekday in [1, 2, 3] else 0
        
        # Day of week effect:
        # Monday: 0 (slight transition lethargy) -> -0.02
        # Tuesday: 1 (peak attendance) -> +0.03
        # Wednesday: 2 (peak attendance) -> +0.04
        # Thursday: 3 (high attendance) -> +0.02
        # Friday: 4 (moderate, weekend anticipation) -> -0.04
        # Saturday: 5 (half day / project lab) -> -0.07
        dow_effects = {
            0: -0.015,
            1: 0.035,
            2: 0.040,
            3: 0.025,
            4: -0.045,
            5: -0.070
        }
        dow_factor = dow_effects.get(weekday, 0.0)
        
        # Weather impact: Heavy monsoon in July/August Pimpri/Pune
        monsoon_rain_impact = 0.0
        if dt.month in [7, 8]:
            # Random rainy day occurrence
            if np.random.rand() < 0.25:
                monsoon_rain_impact = -np.random.uniform(0.08, 0.18)
                
        # Semester progression effect:
        # Attendance starts high in early semester (~90%), dips mid-semester (~78%), rises near exams (~95%)
        day_of_year = dt.timetuple().tm_yday
        seasonal_trend = 0.03 * np.sin(2 * np.pi * day_of_year / 120)
        
        # Exam boost
        exam_boost = 0.0
        if is_exam_week == 1:
            exam_boost = 0.10
        elif is_exam_week == 2:
            exam_boost = 0.14
            
        # Assignment boost
        assign_boost = 0.05 if is_assignment_due else 0.0
        
        # Random noise / illness / personal commitments
        noise = np.random.normal(0, 0.025)
        
        # Final calculated attendance percentage
        rate = base_rate + dow_factor + seasonal_trend + exam_boost + assign_boost + monsoon_rain_impact + noise
        
        # Bounded between 50% and 98%
        rate = max(0.50, min(0.985, rate))
        
        present_count = int(round(rate * total_enrolled))
        absent_count = total_enrolled - present_count
        attendance_percentage = round((present_count / total_enrolled) * 100, 2)
        
        # Weather condition description
        weather = "Heavy Rain" if monsoon_rain_impact < -0.05 else ("Cloudy" if dt.month in [7, 8] else "Clear")
        
        records.append({
            "Date": dt.strftime("%Y-%m-%d"),
            "DayOfWeek": dt.strftime("%A"),
            "Enrolled_Students": total_enrolled,
            "Present_Count": present_count,
            "Absent_Count": absent_count,
            "Attendance_Percentage": attendance_percentage,
            "Is_Exam_Period": 1 if is_exam_week > 0 else 0,
            "Is_Assignment_Deadline": is_assignment_due,
            "Weather_Condition": weather
        })
        
    df = pd.DataFrame(records)
    return df

if __name__ == "__main__":
    df = generate_attendance_dataset()
    output_path = "daily_student_attendance.csv"
    df.to_csv(output_path, index=False)
    print(f"Dataset generated successfully with {len(df)} instructional days.")
    print(df.head(10))
    print("\nSummary Statistics:")
    print(df.describe())
