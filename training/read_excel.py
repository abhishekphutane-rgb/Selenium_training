import xlrd


#xlrd is used to read old Excel files (.xls)
#step1: import xlrd
#step2: open the workbook
#step3:Open the worksheet


path=r'C:\Users\Abhishek\Selenium_Training\Selenium_Traning\Files\M15_Candiates1.xlsx'
excel_workbook=xlrd.open_workbook(path)
print(excel_workbook)  # it will give the object of the workbook Book object
excel_workbook.sheet_by_name('Personal_Data')  # it will give the object of the sheet Sheet object
worksheet=excel_workbook.sheet_by_name('Personal_Data')
print(worksheet)    #sheet object
worksheet.get_rows()  # it will give the rows object
rows=worksheet.get_rows()
#print(rows)  # Generator object it will give the object of the rows it will store like [text:a,text:b] it will store each and evry
# row in the form of list, either you typecast

''' it into list or iterate it using for loop'''
# for row in rows:
#     print(row)  # it will give the list of each and every row
#     for cell in row:
#         print(cell.value)  # it will give the value of each and every cell
#     print('------------------')

for ele in rows:
    print(ele[0].value,ele[1].value,ele[2].value,ele[3].value)  # it will give the value of each and every cell


