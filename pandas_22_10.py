import pandas as pd

# ------------------------------------------------------
# 1. Create sample data 
# ------------------------------------------------------
data = {
    'Company': ['Mastercard', 'Genpact', 'Vodafone', 'Citi', 'Siemens'],
    'Role': ['Java Developer', 'Java Developer', 'Java Developer',
             'Java Developer', 'Scrum Master'],
    'Location': ['Pune', 'Pune', 'Pune', 'Pune', 'Pune'],
    'Portal': ['Indeed', 'Indeed', 'Indeed', 'Indeed', 'Indeed'],
    'Apply_Link': [
        'https://to.indeed.com/aasbfjv8fm9v',
        'https://to.indeed.com/aav24lpn7p4x',
        'https://to.indeed.com/aayycccqwknw',
        'https://to.indeed.com/aavjdzl7f2xw',
        'https://to.indeed.com/aawj9j6bsbsr'
    ],
    'Status': ['Not Applied', 'Not Applied', 'Not Applied',
               'Not Applied', 'Not Applied']
}

# ------------------------------------------------------
# 2. Build the DataFrame
# ------------------------------------------------------
df = pd.DataFrame(data)

# Optional: quick check before saving
print(df.head())
print(f"\nTotal rows: {len(df)}")

# ------------------------------------------------------
# 3. Save to Excel
# ------------------------------------------------------
output_filename = 'Job_Applications_Tracker.xlsx'

df.to_excel(output_filename,  sheet_name='Applications')

print(f"\nExcel file saved as: {output_filename}")
print("Check your script's folder — the file will be sitting right next to it.")
import os
import platform

if platform.system() == 'Windows':
    os.startfile(output_filename)   # opens the file in Excel automatically

