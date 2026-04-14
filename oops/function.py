
# Function in Python
'''def greet(): # define a function
    print("Hello, World!")      

greet() # call the function

def name(name):
    print(f" Hello, {name.title()}!")

name('Suraj') # call the function with argument 'Suraj'
name('John') # call the function with argument 'John'''

'''def  name(first, last):
    full = f"{first} {last}" # concatenate first and last name
    return full.title() # return the full name in title case


name = name('suraj', 'kumar') # call the function with arguments 'suraj' and 'kumar'
print(name) # print the full name'''

# Function with default argument
'''def greet(name = 'Suraj'):
    print(f"Hello, {name.title()}!") # default name is 'Suraj'

greet() # call the function without argument
greet('John') # call the function with argument 'John' '''

# Function with keyword argument
'''def greet(name, age):
    print(f"Hello, {name.title()}! You are {age} years old.") # keyword argument

greet(name='Suraj', age=25) # call the function with keyword arguments
greet(age=30, name='John') # call the function with keyword arguments in different order'''

# Function with variable-length arguments
'''def greet(*names): # *args allows for variable-length arguments
    for name in names:
        print(f"Hello, {name.title()}!") # greet each name

greet('Suraj', 'John', 'Doe') # call the function with multiple arguments
greet('Alice', 'Bob') # call the function with multiple arguments'''

# return a directory of the function
'''def greet(name1, name2, name3): # function with multiple arguments
    person = { # create a dictionary with names as keys and greetings as values
        name1: f"Hello, {name1.title()}!",
        name2: f"Hello, {name2.title()}!",
        name3: f"Hello, {name3.title()}!"
    }
    return person # return a greeting message
greet_dict = greet('Suraj', 'John', 'Doe') # call the function with multiple arguments
print(greet_dict) # print the dictionary returned by the function'''

# preventing function from modification a list
'''def greet(names): # function with a list argument
    names.append('John') # append 'John' to the list (modification)
    print(names) # print the modified list
names = ['Suraj', 'Doe'] # create a list of names
greet(names[:]) # call the function with the list argument
print(names) # print the original list (not modified)
# The original list is not modified because we passed a copy of the list to the function.'''

# using lambda function
'''def greet(name): # function to greet a name
    return f"Hello, {name.title()}!" # return greeting message'''
'''greet= lambda *name: f"Hello, {name.title()}!" # lambda function to greet a name
print(greet('Suraj')) # call the lambda function with argument 'Suraj'
# lambda function is a small anonymous function that can take any number of arguments but can only have one expression. 
# It is often used for short, throwaway functions that are not reused elsewhere in the code.'''
# use off filter() function with lambda function
'''numbers = [1, 2, 3, 4, 5] # list of numbers
even_numbers = list(filter(lambda x: x % 2 == 0, numbers)) # filter even numbers using lambda function
print(even_numbers) # print the list of even numbers
# The filter() function constructs an iterator from elements of an iterable for which a function returns true.
# map() function with lambda function
numbers = [1, 2, 3, 4, 5] # list of numbers
squared_numbers = list(map(lambda x: x ** 2, numbers)) # square each number using lambda function
print(squared_numbers) # print the list of squared numbers
# The map() function applies a given function to all items in an iterable (list, tuple, etc.) and returns a map object (iterator).'''

# using arbitrary keyword arguments
'''def greet(**kwargs): # function with arbitrary keyword arguments
    for key, value in kwargs.items(): # iterate through the keyword arguments
        print(f"{key}: {value}") # print each key-value pair

greet(name='Suraj', age=25, city='Delhi') # call the function with keyword arguments'''

# using docstring
'''def greet(name): # function to greet a name
    """This function greets a person with the given name.""" # docstring
    return f"Hello, {name.title()}!" # return greeting message

greet('Suraj') # call the function with argument 'Suraj'
print(greet.__doc__) # print the docstring of the function
# The docstring is a string literal that occurs as the first statement in a function definition.
# It is used to document the function and can be accessed using the __doc__ attribute of the function.'''



