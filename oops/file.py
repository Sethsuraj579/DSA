# file
# This script demonstrates how to read and write files in Python.
# It includes examples of opening a file, reading its content, writing to it, and appending new content.



# Open the file in read mode and print its content

# Note: Use double backslashes (\\) or raw string (r"") to avoid escape character issues in file paths
# Option 1: Using double backslashes

'''with open ("C:/Users/seths/OneDrive/Desktop/filename.txt") as f:
    content = f.read()
print(content)

# Option 2: Using raw string
with open (r"C:/Users/seths/OneDrive/Desktop/filename.txt") as f:
    content = f.read()
print(content)

# readlines() reads all lines into a list
with open ("C:/Users/seths/OneDrive/Desktop/filename.txt") as f:
    lines = f.readlines()
print(lines)

# read() reads the entire file into a single string
with open ("C:/Users/seths/OneDrive/Desktop/filename.txt") as f:
    for line in f:
        print(line.strip())

#write() writes a string to the file
with open ("C:/Users/seths/OneDrive/Desktop/filename.txt", "w") as f:
    f.write("Hello, world!")
    f.write("\nThis is a new line.")
    f.write("\nThis is another new line.")

# append() appends a string to the file
with open ("C:/Users/seths/OneDrive/Desktop/filename.txt", "a") as f:
    f.write("\nThis line is appended to the file.")
    f.write("\nThis is another appended line.")'''



#Exception Handling
# This script demonstrates how to handle exceptions in Python.
# It includes examples of try-except blocks, raising exceptions, and using finally to execute code regardless of exceptions.


'''print("Exception Handling")
try:
  print(5/0) # This will raise a ZeroDivisionError
except ZeroDivisionError as e:
  print("Error: Division by zero is not allowed.")
  print(e)

# The finally block will execute regardless of whether an exception occurred or not
finally:
  print("This block will always execute.")

file_path = "filename.txt"
try:
    with open(file_path,encoding="UTF-8") as file:
        content = file.read()
except FileNotFoundError:
    print(f"Error: The file '{file_path}' was not found.")
    

except PermissionError:
    print(f"Error: Permission denied to read the file '{file_path}'.")

# Handle other exceptions
except Exception as e:
    print(f"An unexpected error occurred: {e}")
except KeyboardInterrupt:
    print("The operation was interrupted by the user.")
except EOFError:
    print("End of file reached unexpectedly.")
except ValueError:
    print("Invalid value encountered.")
except TypeError:
    print("Type error occurred.")
except IndexError:
    print("Index out of range.")
except KeyError:
    print("Key not found in the dictionary.")
except IsADirectoryError:
    print(f"Error: Expected a file but found a directory: '{file_path}'.")
except OSError:
    print(f"OS error occurred while accessing the file '{file_path}'.")'''

# working with multiple files
'''def count_lines_in_files(file_paths):
    line_counts = {}
    for file_path in file_paths:
        try:
            with open(file_path, encoding="UTF-8") as file:
                lines = file.readlines()
                line_counts[file_path] = len(lines)
        except FileNotFoundError:
            print(f"Error: The file '{file_path}' was not found.")
        except PermissionError:
            print(f"Error: Permission denied to read the file '{file_path}'.")
        except Exception as e:
            print(f"An unexpected error occurred while processing '{file_path}': {e}")
    return line_counts

file_paths = [
    "C:/Users/seths/OneDrive/Desktop/file1.txt",
    "C:/Users/seths/OneDrive/Desktop/file2.txt",
    "C:/Users/seths/OneDrive/Desktop/file3.txt"
]
print("Line counts in files:")
line_counts = count_lines_in_files(file_paths)'''

# working with json files
import json
'''numbers = [1, 2, 3, 4, 5]
filename = "numbers.json"
with open(filename  , "w") as f:
    content= json.dump(numbers, f)
print(content)
# Read the JSON file and print its content
with open(filename, "r") as f:
    loaded_numbers = json.load(f)
print(loaded_numbers)'''

# working with csv files
# Csv (Comma-Separated Values) files are commonly used for storing tabular data.
# They can be easily read and written using the csv module in Python.   

import csv

'''data = [
    ["Name", "Age", "City"],
    ["Alice", 30, "New York"],
    ["Bob", 25, "Los Angeles"],
    ["Charlie", 35, "Chicago"]
]
filename = "data.csv"
with open(filename, "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerows(data)
with open(filename, "r") as f:
    reader = csv.reader(f)
    for row in reader:
        print(row)'''

