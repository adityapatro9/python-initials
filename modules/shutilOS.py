# Shutil and OS Modules helps to read and locate the files, folders and perform actions on them

import os
import shutil

current_dir = os.getcwd()
print(f'Current dir : {current_dir}')


f = open('myDetails.txt', 'w+')
f.write("My name is Aditya Patro")
f.close()



print(os.listdir(current_dir))
print(os.listdir('C:\\Users\\patro\\Downloads'))

