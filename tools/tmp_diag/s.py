import sys
sys.path.insert(0,'tools')
import drive_sync as D,openpyxl
p=D.unduh('1FBVLRkWNNbP_T7VzA1HzEi4EqNE5rTrR','/tmp/s.xlsx')
wb=openpyxl.load_workbook(p,read_only=True,data_only=True);print('SHEETS',wb.sheetnames)
ws=wb['Raw']
for i,r in enumerate(ws.iter_rows(max_row=4,max_col=16,values_only=True)):print('ROW',i+1,r)
