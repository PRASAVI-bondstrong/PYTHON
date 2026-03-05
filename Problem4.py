import os

# path of directory
path = "/"

# get list of files and folders
files = os.listdir(path)

# print contents
for file in files: 
    print(file)