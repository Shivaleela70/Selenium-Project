from openpyxl import workbook

excel_workbook = workbook()

worksheet=excel_workbook.active

worksheet.title = 'personal_info'

worksheet['A1']='name'
worksheet['B1']='place'
worksheet['C1']='contact'
worksheet['D1']='email'

data_list=[
    ['shiv','india',2345436576,shivleela@gmail.com],
    ['mona','japan',8769543678,mona@gmail.com],
    ['siri','usa',3456782987,siri@gmail.com]
]

for row in data_list:
    worksheet.append(row)

excel_workbook.save('personal_info.xlsx')