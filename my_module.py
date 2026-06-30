#____________function 1_________________

def reverse_string(text):
    """Returns the string in a reverse order"""
    return text[::-1]

#____________function 2__________________

def count_vowels(text):
    """Counts the number of vowels in a string"""
    return sum(1 for ch in text if ch in "aeiouAEIOU")

#____________function 3_______________

def is_palindrome(text):
    """"Checks if the word reads the same forwards and backwards, and returns True"""
    cleaned = text.lower().replace(" ", "")
    return cleaned == cleaned[::-1]

#_______________function 4_____________
VERSION = "1.0"

#_______________function 5_____________

def area_of_circle(radius):
    """Calculates the area of a circle"""
    import math
    Area = math.pi * radius ** 2
    return Area

#_____________function 6________________

def perimeter_of_rectangle(length, breadth):
    """Calculates the perimeter of a rectangle"""
    perimeter = 2*length + 2*breadth
    return perimeter

#______________function 7_________________

def grade_summary(*scores, subject="General"):
    """to obtain the grade summary of a student from a group of scores"""
    if len(scores) == 0:
        return "No scores provided"
    
    highest = scores[0]
    lowest = scores[0]
    
    for score in scores:
        if score > highest:
            highest = score
            
        if score < lowest:
            lowest = score
            
    average = sum(scores) / len(scores)
    
    return f"Subject: {subject} | Scores: {scores} | Highest: {highest} |Lowest: {lowest} | Average: {average:.1f}"
            
    
 #_____________________function 8___________________   

def student_card(name, cohort, **kwargs):
    """"to design a students card with descriptions of the student"""
    print(f"{'Name'.ljust(12)}: {name}")
    print(f"{'Cohort'.ljust(12)}: {cohort}")
    
    for key, value in kwargs.items():
        print(f"{key.capitalize().ljust(12)}: {value}") 