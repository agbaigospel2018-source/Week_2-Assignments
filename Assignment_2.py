#____________To write a code to rename files in a folder______________

import os

folder_path = input("Enter the folder path: ") #to rquest the folder path

files = os.listdir(folder_path) # to get a list of everything in the folder

jpg_files = [] #initialize an empty list

for file in files:
    if file.lower().endswith(".jpg"): #to check if the files in the folder end with .jpg
        jpg_files.append(file)
        
jpg_files.sort() #sort the filenames alphabetically

counter = 1 #counter that counts the files apended

for file in jpg_files:
    old_name = os.path.join(folder_path, file) #creates the full path of the old image name
    new_name = f"IMG{counter:02d}.jpg" #renames the files
    new_name = os.path.join(folder_path, new_name) #creates the path to the new image name 
    os.rename(old_name, new_name)
    counter += 1

print("All JPG files have been renamed successfuly")
