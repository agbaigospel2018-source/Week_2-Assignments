"""
  To write a code to print certain shapes an diagrams.  
"""

# _________________________shape 1 (Diamond)______________________

# for the top half
for i in range(1, 16):
  print()
  print( " " * (16-i) + "*" * (2 * i - 1))
    
#for the bottom half
for i in range(15, 0, -1):
  print()
  print(" " * (16 - i) + "*" * (2 * i - 1))
    
# ________________________shape 2_______________

# for i in range(1, 10):

  print()
  print( " " * (10-i) + "*" * (2 * i - 1))
  
# ______________________shape 3 ________________

for i in range(5, 0 , -1):
  print()
  print ("*   " * i)
  
# ____________________shape 4 _______________________

# for the top half
for i in range(1, 6):
  print()
  print("*   " * i)
  
# for the bottom half
for i in range (4, 0, -1):
  print()
  print ("*   " * i)
  
# _________________shape 5_______________________________

for i in range(5, 0, -1):
  star = ("* " * i)
  print(star.rjust(6 * 2))
  print()
  
# _________________shape 6_____________________

for i in range(6):
  print()
  print("*  " * i)
  
# _______________shape 7________________
rows = 9
max_width = 2 * rows - 1

for i in range(rows, 0, -2):
  stars = ("* " * i).rstrip()
  print(stars.center(max_width))
  
# _____________shape 8_________________
# for the top half
rows = 7
max_width = 2 * rows - 1

for i in range(rows, 0, -1):
  stars = ("* " * i).rstrip()
  print(stars.center(max_width))
  
#for the botom half
rows = 7
max_width = 2 * rows - 1

for i in range(1, 8, 1):
  stars = ("* " * i).rstrip()
  print(stars.center(max_width))
  
#___________shape 9______________

for i in range(1, 6, 1 ):
  stars =  ("* " * i)
  print(stars.rjust(12))
   

#___________shape 10_____________

#for the top half
for i in range(1, 5):
  left = "* " * i
  middle = " " * (2 * (5 - i))
  right = ("* " * i).rjust(10)
  print(left + middle + right)
print("* " * 10)

#for the bottom left quarter
for i in range(4, 0, -1):
  left = "* " * i
  middle = " " * (2 * (5 - i))
  right = ("* " * i).rjust(10)
  print(left + middle + right)
  
#______________shape 11_____________

#for the top half
for i in range(1, 5):
  right = ("* " * i)
  print(right.rjust(10))
print("* " * 5)


# #for the bottom half
for i in range(4, 0, -1):
  right = ("* " * i)
  print(right.rjust(10))
  
#___________shape 12____________

rows = 9
max_width = 2 * rows - 1
for i in range(rows, 0, -2):
  stars = ("* " * i).rstrip()
  print(stars.center(max_width) + " " + stars.center(max_width))
  
#____________shape 13___________

for i in range(1, 9, 2):
  a = " " * (9-i) + "*" * (2 * i - 1)
  print(a + a.rjust(18) )
print("*" * 35)
  

  