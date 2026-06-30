#_________A code to write/append to a CSV file_____________

import os
import csv

file_name = input("Enter the name of the csv file: ") #to request input of the file name to be checked

if not file_name.endswith(".csv"): #to check if the file name ends in .csv and to add it if it does not
    file_name += ".csv"

if os.path.exists(file_name): #checks if the file exists or not
    print("File existing")
else:
    print("FIle does not exist. Creating file")   
    
    with open(file_name, "w", newline="") as file: #opens the file, modifies it and closes it immediately
        writer = csv.writer(file) #this 'writer' becomes a tool for writing rows into a csv file as will be used in the next line
        writer.writerow(["name", "age", "gender"])
        
name = input("Enter your name: ")
age = input("Enter your age: ")
gender = input("Enter your gender: ")

with open(file_name, "a", newline="") as file: #opens the file, modifies it and closes it immediately
        writer = csv.writer(file) #this 'writer' becomes a tool for appending rows into a csv file as will be used in the next line
        writer.writerow(["name", "age", "gender"])
        
print("Information successfuly written to the CSV  file")
    
