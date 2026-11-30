"""
student_grades_pandas.py

Full example: handling missing data, row-wise calculations,
and merging two tables with pandas.
"""

import pandas as pd
import numpy as np

# ------------------------------------------------------
# 1. Student scores (with some missing values, like real data)
# ------------------------------------------------------
scores = pd.DataFrame({
    'Student_ID': [101, 102, 103, 104, 105],
    'Name': ['Aisha', 'Rohan', 'Priya', 'Karan', 'Neha'],
    'Math': [78, 65, np.nan, 90, 55],
    'Science': [82, np.nan, 74, 88, 60],
    'English': [70, 72, 68, np.nan, 65]
})

print("Original data:")
print(scores)

# ------------------------------------------------------
# 2. Check missing values
# ------------------------------------------------------
print("\nMissing values per column:")
print(scores.isnull().sum())

# ------------------------------------------------------
# 3. Fill missing scores with each subject's average
# ------------------------------------------------------
scores['Math'] = scores['Math'].fillna(scores['Math'].mean())
scores['Science'] = scores['Science'].fillna(scores['Science'].mean())
scores['English'] = scores['English'].fillna(scores['English'].mean())

print("\nAfter filling missing values:")
print(scores)

# ------------------------------------------------------
# 4. Row-wise calculations: average + pass/fail
# ------------------------------------------------------
scores['Average'] = scores[['Math', 'Science', 'English']].mean(axis=1)
scores['Result'] = scores['Average'].apply(lambda x: 'Pass' if x >= 60 else 'Fail')

#axis=1 : moves horizontally the column-|
#                                       |- for finding average we use axis                
#axis =0 : vertically rows average     -|

print("\nWith Average and Result columns:")
print(scores[['Name', 'Average', 'Result']])

# ------------------------------------------------------
# 5. Merge with attendance data (separate table, like a SQL JOIN)
# ------------------------------------------------------
attendance = pd.DataFrame({
    'Student_ID': [101, 102, 103, 104, 105],
    'Attendance_%': [95, 80, 88, 92, 60]
})

combined = pd.merge(scores, attendance, on='Student_ID')

print("\nCombined data (scores + attendance):")
print(combined[['Name', 'Average', 'Attendance_%', 'Result']])

# ------------------------------------------------------
# 6. Flag at-risk students (passing but low attendance)
# ------------------------------------------------------
at_risk = combined[(combined['Result'] == 'Pass') & (combined['Attendance_%'] < 75)]

print("\nAt-risk students (passing grades, but attendance below 75%):")
print(at_risk[['Name', 'Attendance_%']])

# ------------------------------------------------------
# 7. Save final combined table to Excel
# ------------------------------------------------------
output_filename = 'student_report.xlsx'
combined.to_excel(output_filename, index=False, sheet_name='Report')

print(f"\nFull report saved as: {output_filename}")

import os
import platform

if platform.system() == 'Windows':
    os.startfile(output_filename)   # opens the file in Excel automatically

