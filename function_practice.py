"""
To practice and understand functions, defining them and executing them. 

1. *args are used whenyou want to define a funtion with an unknown numner of inputs.   
# """

# def addition(*args):
#     """This function add or sums the numbers received from the user.""" #provides documentation for the function.
#     result = sum(args)
#     return result #Without this return statement, the fuction produces None as its result but does not crash the code.

# print(addition(10, 20, 30))
# print(addition.__doc__) #This returns the documentation for the function which is the information contained in the docstring.


""" POSITIONAL PARAMETERS IN FUNCTIONS"""
# def describe_person(name, age):
#     return f"{name} is {age} years old" #name has to come before age or else a syntax error.

# print(describe_person("Ada", 25))


"""DEFAULT PARAMETERS"""
# def greet(name, greeting="Hello"): #greeting="Hello" is a default parameter which can be overrided with another value or just left to default. As seen here, a default parameter always comes after a non-default one.
#     return f"{greeting}, {name}!"

# print(greet("Bob"))

# print(greet("Bob", "Hi")) #here Hi overrides the original Hello of the function. Note that what is to be used to override must come in the same positon with the original as in the function

""" KEYWORD AREGUEMENTS
Remember that arguements are just parameters that have now been put in use, inside the paranthesis of the function name. In keyword arguements, the arguements are named, and the order in which they appear do not matter becuase python knows which should logically come before which.
Keyword arguements are almost like the opposite of positional parameters.
"""

# print(describe_person(age=30, name="Ada"))

"""(*args)
    *args allows your function to run on an nundefined number of inputs. without them, a funtion is restricted to the predefined limit.
"""

# def average(*args):
#     """calculates the aveerages of any given number of values"""
#     if not args: #just in case the funtion is called empty
#         return 0
#     return sum(args) / len(args)

# def print_all(*args):
#     for i, value in enumerate(args, 1): #args are tuples, they cn be looped through
#         print(f"Item {i}: {value}")

# print_all("Pyhton", "Django", "PostgreSQL", "Docker")

"""(**kwargs)
kwargs collect key=value pairs into a dictionary unlike args which collect data into a tuple.
"""

# def build_profile(**kwargs):
#     """build user profile from any number of named feilds."""
#     profile = {}
#     for key, value in kwargs.items():
#         profile[key] = value
#     return profile
    
# user = build_profile(name="Ada", age=25, city="Lagos", role="Lead Developer")
# print(user)

 #----------------------*args and **kwargs can be used at the same time------------------

# def flexible(*args, **kwargs):
#     print(f"Positional: {args}")
#     print(f"Keyword: {kwargs}")
    
# flexible(1, 2, 3, name="Ada", city="London")

#_________________________try this now____________________________________

# def greet(name, greeting="Hello"):
#     """sends a greeting messgae to the caller"""
#     message = f"{greeting}, {name}"
#     return message

# print(greet("Timothy", "Hi"))

# def sum_all(*args):
#     """Gives the sums of all values entered"""
#     if not args:
#         return 0
#     return sum(args)

# print(sum_all())

def build_config(**kwargs):
    """To build configuration of user data"""
    config = {}
    for key, value in kwargs.items():
        config[key] = value
    return config
    
print(build_config(name="Ada", DOB= 23, location="Lagos", occupation= "Doctor"))    