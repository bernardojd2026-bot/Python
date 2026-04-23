"""
File Management System Coded in Python (In-Progress)
----------------------------------------------------
JoeDB
"""
import os
import shutil

# Directory specification
directory = "/home/joe/Documents/Resume"
target = "/home/joe/Sort"

# How files will be sorted
file_extensions = {
    'pdf': 'PDFs',
    'png': 'Images',
    'jpg': 'Images',
    'jpeg': 'Images',
    'gif': 'Images',
    'doc': 'Documents',
    'docx': 'Documents',
    'txt': 'Documents',
    'csv': 'Data',
    'xlsx': 'Data',
    'xip': 'Archives',
    'exe': 'Executables',
    'mp3': 'Audio',
    'wav': 'Music',
    'mp4': 'Videos'
}

# Operation that gets a list of files in the folder
files = os.listdir(directory)

for file in files:
    if(file.lower().endswith(tuple(file_extensions))):
        print(files)







# for filename in os.listdir(directory):


# Is it a text file, spreadsheet, video, or photo?


# File date?


