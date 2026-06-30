import my_module as mm

# print(mm.reverse_string("Gospel is a boy").split())

# print(mm.count_vowels("Umbrella is a great tool for the rainy day"))

# print(mm.is_palindrome("Radar"))

# radius = float(input("Enter the radius of the circle: "))
# print(f"{mm.area_of_circle(radius):.2f}cm")

# length = float(input("Enter the legth of the rectangle: "))
# breadth = float(input("Enter the breadth of the rectangle: "))

# print(f"The perimeter of the rectangle is {mm.perimeter_of_rectangle(length, breadth):.2f}cm")

# scores = []

# score1 = int(input("Enter your 1st score: "))
# scores.append(score1)
# score2 = int(input("Enter your 2nd score: "))
# scores.append(score2)
# score3 = int(input("Enter your 3rd score: "))
# scores.append(score3)

# subject = input("Enter your subject: ")

# print()
# print(mm.grade_summary(*scores, subject=subject))

# name = input("Enter your name: ")
# cohort = input("Enter your cohort: ")
# track = input("Enter your trainig track: ")
# email = input("Enter your email: ")
# level = input("Enter your level: ")

# print()
# print("=" * 20)
# mm.student_card(name, cohort, track= track, email= email, level= level)
# print("=" * 20)

# try:
#     file = open("function_practice.py", "r")
#     content = file.read()
# except FileNotFoundError:
#     print("data.csv does not exist.")
#     content = None
# else:
#     print(f"File loaded: {len(content)} characters")
# finally:
#     try:
#         file.close()
#     except:
#         pass
#     print("File operation complete.")

# def safe_divide(a, b):
#     try:
#         result = a / b
#         print("Division successful.")
#         return result
#     except Exception as e:
#         print(f"Something unexpected happened: {e}")
        # return None
    # except TypeError:
    #     print("Erro: Both values must be numbers.")
    #     return None
    
# safe_divide(10, 0)

# import math 
# def circle_stats(radius):
#     """returns the circumference and area of the circle"""
#     Area = math.pi * radius ** 2
#     circumference = 2 * math.pi * radius
#     return Area, circumference

# area, circumference = circle_stats(7)
# print(f"{area:.2f}")
# print(f"{circumference:.2f}")

# def validate_username(username):
#     """validates and returns username"""
#     if len(username) < 4:
#         return False, "Username must be at least 4 characters long."
#     if ' ' in username:
#         return False, "Username cannot contain spaces."
#     if not username[0].isalpha():
#         return False, "Username must start with a letter"
#     return True, username

# def min_and_max (numbers):
#     return min(numbers), max(numbers)

# _, biggest = min_and_max([2, 4, 65, 1])
# print("Biggest:", biggest)

# def summarise(numbers):
#     average = sum(numbers) / len(numbers)
#     return min(numbers), max(numbers), average

# minimum, maximum, average = summarise([12, 45, 7, 93, 28])
# print(f"The lowest number is: {minimum}")
# print(f"The highest number is: {maximum}")
# print(f"The average of the numbers are: {average:.2f}")

# print(f"Min: {minimum} | Max: {maximum} | Avg: {average:.2f}")

# def list_students():
#     """Function to create a list of students """
#     #TODO: add code block to generate a list of students
#     pass

# def get_student():
#     """Function to call up students by name"""
#     #TODO: add code block to call up a specific student
#     pass

# def safe_divide(a, b):
#     try:
#         result = a / b
#         pass
#         return result
        
#     except ZeroDivisionError:
#         pass
#         return None
    
# print(safe_divide(10, 2))
# print(safe_divide(20, 0))

from decimal import Decimal, getcontext
getcontext().prec = 50
# count = 0
def sort(a, b):
    a = Decimal(str(a))
    b = Decimal(str(b))
    if a > b:
        try:
            result = a / b
            return result
        except ZeroDivisionError:
            return "Error: You cannot divide by zero"
    if a < b:
        result = a ** (-1 * b)
        return result
    if a == b:
        result = a * b
        return result

# while True:
#     try:
#         ada = float(input("Enter a number in digits: "))
#         break
#     except ValueError:
#         print("Invalid number.")
    
# while True:
#     try:
#         obi = float(input("Enter another number in digits: "))
#         break
#     except ValueError:
#         print("Invalid number")

# print(sort(ada, obi))

# discount = 0.10        
# def calculte_total(prices):
#     total = sum(prices) * (1 - discount)
#     return total

# result = calculte_total([500, 300, 800])
# print(f"Discount applied: {discount}")
# print(f"Total: {result}")

request_count = 0

# def handle_request(path):
#     """process a request and track how many have been handled"""
#     global request_count
#     request_count += 1
#     print(f"Request {request_count} : {path}")
    
# handle_request("/home")
# handle_request("/about")
# handle_request("/contact")

# score = 0
# def add_points(points):
#     global score
#     score = score + points
    
# add_points(10)
# add_points(25)
# print(score)

# visit_count = 0
# def record_visit(count):
#     count += 1
#     return count
    
# visit_count = record_visit(visit_count)
# visit_count = record_visit(visit_count)
# visit_count = record_visit(visit_count)
# print(visit_count)

# def record_visit_v2(visit_count):
#     visit_count += 1
#     return visit_count

# visit_count = 0
# visit_count = record_visit_v2(visit_count)
# visit_count = record_visit_v2(visit_count)
# visit_count = record_visit_v2(visit_count)
# print(visit_count)

# page_views = {}

# def record_page(path):
#     """Updates path visit for the given page path"""
#     global page_views
#     if path in page_views:
#         page_views[path] += 1
#     else: 
#         page_views[path] = 1
        
# def get_top_page():
#     """finds the path with the most visits"""
#     if not page_views:
#         return None
#     top_path = max(page_views, key = page_views.get)
#     return top_path

# record_page("/home")
# record_page("/home")
# record_page("/about")
# record_page("/contact")
# record_page("/about")
# record_page("/home")

# print(page_views)
# print(get_top_page())

# try:
#     file = open("paper2.py", "r")
#     content = file.read()
# except FileNotFoundError:
#     print("data.csv does not exist.")
#     content = None
# else:
#     print(f"File leaded: {len(content)} characters")
# finally:
#     try:
#         file.close()
#     except:
#         pass
#     print("File operation complete.")
    
# with open("paper2.py") as file:
#     content = file.read()
       
# def ger_valid_score(prompt):
#     """To obtain a vlid score (0 - 100)"""
#     while True:
#         try:
#             score = float