# This is your first Python program
#print("Hello, World!")

'''menu = ['hello', 'world', 'python', 'programming']
print(menu)
print(menu[0].title())
print(menu[1].title())
print(menu[2].upper())
print(menu[3].lower())
print(menu.index('hello')) #index of hello
print(menu.pop(0)) # remove and return the last item
print(menu.append('hello')) # append hello to the end of the list
print(menu.extend(['hello', 'world'])) # extend the list with hello and world
print(menu.count('hello')) # count of hello
print(menu.remove('hello')) # remove hello from the list
print(menu.sort()) # sort the list in ascending order
print(menu.sort(reverse=True)) # sort the list in descending order
print(menu.reverse()) # reverse the list
#print(menu.clear()) # clear the list
print(menu.copy()) # copy the list
print(menu.insert(0, 'bye')) # insert bye at index 0
print(menu) # print the list 
print(menu[0:2]) # print the first two items of the list
print(menu[2:]) # print the items from index 2 to the end of the list
print(menu[:2]) # print the items from the beginning of the list to index 2
print(menu[-1]) # print the last item of the list
del menu[0]
print(menu) # delete the first item of the list'''

# looping with lists
'''magician = ['alice', 'bob', 'charlie', 'david']
for magician in magician:   
    print(magician)'''

# using range() to loop through a list
'''for value in range(1, 5): # range(1, 5) will give 1, 2, 3, 4
    print(value)

# using range() to create a list of numbers
numbers = list(range(1, 6)) # range(1, 6) will give 1, 2, 3, 4, 5
print(numbers)

# using range() to create a list of even numbers
even_numbers = list(range(2, 11, 2)) # range(2, 11, 2) will give 2, 4, 6, 8, 10
print(even_numbers)

# using range() to create a list of square numbers
squares = [] # empty list
for value in range(1, 11): # range(1, 11) will give 1, 2, 3, 4, 5, 6, 7, 8, 9, 10
    square = value ** 2 # square of value
    squares.append(square) # append square to the list
print(squares) # print the list of squares'''

# using list comprehension to create a list of square numbers
'''squares = [value ** 2 for value in range(1, 11)] # list comprehension
print(squares) # print the list of squares'''

# simple statistics with a list
'''# minimum, maximum, sum, average, and length of a list
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print(min(numbers)) # minimum of the list
print(max(numbers)) # maximum of the list
print(sum(numbers)) # sum of the list
print(len(numbers)) # length of the list
print(sum(numbers) / len(numbers)) # average of the list'''

# Tuple

'''tuple = (1, 2, 3, 4, 5) # tuple is immutable
print(tuple) # print the tuple
print(tuple[0]) # print the first item of the tuple
print(tuple[1:3]) # print the items from index 1 to 3
print(tuple[-1]) # print the last item of the tuple
print(tuple.index(1)) # index of 1 in the tuple
print(tuple.count(1)) # count of 1 in the tuple

for item in tuple: # loop through the tuple
    print(item) # print the item

tuple = ('hi', 'hello', 'world') # tuple with strings
print(tuple) # print the tuple
print(tuple[0]) # print the first item of the tuple
print(tuple[1:3]) # print the items from index 1 to 3'''

# List of tuples
'''list_of_tuples = [(1, 2), (3, 4), (5, 6)] # list of tuples
print(list_of_tuples) # print the list of tuples
print(list_of_tuples[0]) # print the first tuple of the list
print(list_of_tuples[0][0]) # print the first item of the first tuple
print(list_of_tuples[0][1]) # print the second item of the first tuple
print(list_of_tuples[1]) # print the second tuple of the list'''

#set
'''set = {'hi', 'hello', 'world'} # set is unordered and unindexed
print(set) # print the set
print(set.add('hi')) # add hi to the set
print(set.remove('hello')) # add hello to the set
print(set.pop()) # remove and return an arbitrary item from the set
print(set) # print the set'''



# Dictionary
'''dict = {'name': 'Alice', 'age': 25, 'city': 'New York'} # dictionary with key-value pairs
print(dict) # print the dictionary
print(dict['name']) # print the value of key name
print(dict['age']) # print the value of key age
print(dict['city']) # print the value of key city
print(dict.get('name')) # print the value of key name using get() method
print(dict.get('age')) # print the value of key age using get() method
print(dict.get('city')) # print the value of key city using get() method
print(dict.keys()) # print the keys of the dictionary
print(dict.values()) # print the values of the dictionary
print(dict.items()) # print the items of the dictionary
print(dict.pop('name')) # remove and return the value of key name
print(dict) # print the dictionary after removing key name
print(dict.popitem()) # remove and return an arbitrary key-value pair from the dictionary
print(dict) # print the dictionary after removing an arbitrary key-value pair
print(dict.clear()) # clear the dictionary'''