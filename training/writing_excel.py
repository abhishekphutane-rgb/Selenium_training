''' to write into excel we use openpyxl module
to install it use pip install openpyxl'''

import openpyxl
from openpyxl import Workbook

## initialize a excel file
workbook=Workbook()  # create a workbook object

##initialize a sheet
worksheet=workbook.active

#Set title for the worksheet
workbook.title='Personal_Data'

## Enter the data into the sheet
worksheet['A1']='Name'
worksheet['B1']='Place'
worksheet['C1']='Phone_Num'
worksheet['D1']='Email_ID'


# Entering multiple rows of data
data_list=[
    ['Abhishek','Bangalore',9876543210,'abhi@gmail.com'],
    ['Ramya','Chennai',8765432109,'ramya@gmail'],
    ['Gayatri','Hyderabad',7654321098,'as@gmail.com'],
    ['Sowmya','Pune',6543210987,'we@gmailcom'],
    ['Aishwarya','Mumbai',5432109876,'asw@gmail.com']
]
for data in data_list:
    worksheet.append(data)

## Save the excel file
#workbook.save('M15_Candiates.xlsx')

workbook.save(r'C:\Users\Abhishek\Selenium_Training\Selenium_Traning\Files\M15_Candiates1.xlsx')

