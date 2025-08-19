import pandas as pd

try:
  #Read the Excel file
  df = pd.read_excel('Book1.xlsx', sheet_name=0, engine="openpyxl")
  
  #Display the contents
  print(df)
except FileNotFoundError:
  print("File Not found")
except Exception as e:
  print("Error:", e)
  
 
