import pandas as pd

s = pd.Series([10, 20, 30], index=['a', 'b', 'c'])
#print(s)

data = {
    'Name': ['Sanika', 'Ravi', 'Meera'],
    'Age': [26, 30, 24],
    'City': ['Pune', 'Hyderabad', 'Bangalore']
}
df = pd.DataFrame(data)
#print(df)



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
'''
# ------------------------------------------------------
# 4. (Optional) Auto-open the file after creating it — Windows only
# ------------------------------------------------------
import os
import platform

if platform.system() == 'Windows':
    os.startfile(output_filename)   # opens the file in Excel automatically


##==============================================================

import pandas as pd 

# ------------------------------------------------------
# 1. Sample sales data
# ------------------------------------------------------
data = {
    'Date': ['2026-01-05', '2026-01-06', '2026-01-06', '2026-01-07',
              '2026-01-07', '2026-01-08', '2026-01-08'],
    'Product': ['Laptop', 'Mouse', 'Laptop', 'Keyboard',
                'Mouse', 'Laptop', 'Keyboard'],
    'City': ['Pune', 'Pune', 'Hyderabad', 'Bangalore',
             'Pune', 'Hyderabad', 'Bangalore'],
    'Units_Sold': [2, 5, 1, 3, 4, 2, 2],
    'Price': [55000, 500, 55000, 1200, 500, 55000, 1200]
}

df = pd.DataFrame(data)
df['Date'] = pd.to_datetime(df['Date'])          # convert text to real dates
df['Revenue'] = df['Units_Sold'] * df['Price']    # new column

print(df)
output_filename = 'Job_Applications_Tracker.xlsx'

df.to_excel(output_filename,index=False,  sheet_name='Applications')

print(f"\nExcel file saved as: {output_filename}")
print("Check your script's folder — the file will be sitting right next to it.")

import os
import platform

if platform.system() == 'Windows':
    os.startfile(output_filename)   # opens the file in Excel automatically

'''






    
