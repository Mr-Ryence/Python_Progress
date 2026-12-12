##### creating file using with keyword.
# with open("second.txt", "w+") as f:
#     f.write("This is my second file in file handling.")
#     result = f.read()
#### reading file using with keyword.
# with open('second.txt', 'r') as f: 
#      print(f.read())
##### append file using with keyword.
with open('second.txt', 'a') as f: 
     f.write("\nThis is my extra line for second file in file handling.")
     