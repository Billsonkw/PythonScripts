import openpyxl
import pandas as pd
import shutil

# NOTE: When making changes to file names, the slashes are forward / (like Linux)

ruby_report_path = '//RUBY/Finance$/OCIT-TEST-PF-91/RDMTX951-REPORT.TXT'

excel_template_path = 'C:/Temp/Projects/Current/ITSD-585251 Delinquent Properties - Laura/RDMTX951-REPORT-TEMPLATE.xlsx'

excel_report_path  = 'C:/Temp/Projects/Current/ITSD-585251 Delinquent Properties - Laura/ITSD-585251-REPORT.xlsx'

# Copy in the template 
shutil.copy(excel_template_path, excel_report_path)

# Load the workbook and select the active sheet
workbook = openpyxl.load_workbook(excel_report_path, data_only=True)
sheet = workbook.active

# Open the file in read mode outside the loop
i = 1
l = 0
with open(ruby_report_path, 'r') as file:  # This is the report from the mainframe job
    for line in file:
        l += 1
        if '|' in line and l > 1:
            i += 1   
            values = line.split('|')
            sheet.cell(row=i, column=1, value=str(values[0]))
            sheet.cell(row=i, column=2, value=str(values[1]))
            sheet.cell(row=i, column=3, value=str(values[2]))
            sheet.cell(row=i, column=4, value=str(values[3]))
            sheet.cell(row=i, column=5, value=str(values[4]))
            sheet.cell(row=i, column=6, value=str(values[5]))
            sheet.cell(row=i, column=7, value=str(values[6]))
            sheet.cell(row=i, column=8, value=str(values[7]))
            sheet.cell(row=i, column=9, value=str(values[8]))
            sheet.cell(row=i, column=10, value=str(values[9]))            

workbook.save(excel_report_path)

workbook.close()

print("Script executed successfully.")
