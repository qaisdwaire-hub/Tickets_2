import os

file_path ="grades.txt"

if os.path.exists(file_path):
 try:
  with open(file_path,"r") as f:
      data = f.read()
      print(data)
 except Exception as e:
     print(f"erorr: {e}")
else:
     print(f"file {file_path} not found")
