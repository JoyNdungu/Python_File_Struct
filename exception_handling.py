#Error Handling in Python

try: 
  with open("readme.md", "r") as file:
    data = file.read()
except FileNotFoundError:
  print("File not found. Please check the file")
    
    
