name = input("What is your name: ")
print(f"Welcome, {name}.")

while True:
    try:
        shape = int(input("Here is a list of the available shapes to choose from.\nEnter a corresponding number to choose a shape to print.\n1. Left Triangle\n2. Right triangle\n3. Inverted left triangle\n4. Inverted right triangle\n5. Paschal's left triangle\n6. Paschal's right triangle\n7. Diamond\n8. Pyramid\n9. Double pyramid\n10. Inverted pyramid\n11. Inverted double pyramid\n12. Hourglass\nPlease choose: "))
        if 1 <= shape <= 12:        
            rows = input("How many rows is the shape to have: ")
            if rows.isdigit():
                break
            else:
                print("Please enter a number.") 
    except ValueError:
        print("Enter a valid number.")     

shape_choice = int(shape)
row_choice = int(rows)

if shape_choice == 1:
    for i in range(row_choice + 1):
        print("*  " * i)
elif shape_choice == 2:
    for i in range(row_choice + 1):
        stars =  ("* " * i)
        print(stars.rjust(row_choice * 2))
elif shape_choice == 3:
    for i in range(row_choice, 0, -1 ):
        print("* " * i)
elif shape_choice == 4:
    for i in range(row_choice, 0, -1):
        star = ("* " * i)
        print(star.rjust(row_choice * 2))
elif shape_choice == 5:
    for i in range(1, row_choice + 1):
        print("*   " * i)
    for i in range (row_choice - 1, 0, -1):
        print ("*   " * i)
elif shape_choice == 6:
    for i in range(1, row_choice + 1):
        right = ("* " * i)
        print(right.rjust(row_choice * 2))
    for i in range(row_choice, 0, -1):
        right = ("* " * i)
    print(right.rjust(row_choice * 2))
elif shape_choice == 7:
    for i in range(1, row_choice + 1):
        print( " " * (row_choice-i) + "*" * (2 * i - 1))
    for i in range(row_choice, 0, -1):
        print(" " * (row_choice - i) + "*" * (2 * i - 1))
elif shape_choice == 8:
    for i in range(1, row_choice + 1):
        print( " " * (row_choice + 1 - i) + "*" * (2 * i - 1))
elif shape_choice == 9:
    for i in range(1, row_choice + 1):
        a = (" " * (row_choice + 1 - i) + "*" * (2 * i - 1))
        print(a + a.rjust(row_choice * 2))
elif shape_choice == 10:
    max_width = 2 * row_choice - 1
    for i in range(row_choice, 0, -1):
        stars = ("* " * i).rstrip()
    print(stars.center(max_width))
elif shape_choice == 11:
    max_width = 2 * row_choice - 1
    for i in range(row_choice, 0, -1):
        stars = ("* " * i).rstrip()
        a = stars.center(max_width)
        print(a + a) 
elif shape_choice == 12:
    max_width = 2 * row_choice - 1
    for i in range(row_choice, 0, -1):
        stars = ("* " * i).rstrip()
        print(stars.center(max_width))
    max_width = 2 * row_choice - 1
    for i in range(1, row_choice + 1, 1):
        stars = ("* " * i).rstrip()
        print(stars.center(max_width))
else:
    print("Please enter a number between 1 and 12.")