# define an object class in Python
'''class  make:
    def __init__(self, name, age): # constructor
        self.name = name # instance variable
        self.age = age # instance variable

    def display(self): # method to display the object
        return f"Name: {self.name}, Age: {self.age}" # display the object

make1 = make('Suraj', 25) # create an object of class make
make1.display() # call the display method of object make1

make2 = make('John', 30) # create an object of class make
make2.display() # call the display method of object make2 '''

# define a class in Python
"""class car:
    def __init__(self, make, model, year): # constructor
        self.make = make # instance variable
        self.model = model # instance variable
        self.year = year # instance variable
        self.odometer_reading = 0 # instance variable with default value

    def display(self): # method to display the object
            return f"Car: {self.make} {self.model}, Year: {self.year}" # display the object
    def read_odometer(self): # method to read the odometer
            return f"Odometer: {self.odometer_reading} miles"
    def update_odometer(self, mileage): # method to update the odometer
            if mileage >= self.odometer_reading:
                self.odometer_reading = mileage # update the odometer
            else: # prevent negative mileage
                print("You can't roll back an odometer!")
    def increment_odometer(self, miles): # method to increment the odometer
            self.odometer_reading += miles
    def fill_gas_tank(self): # method to fill the gas tank
            return "Filling the gas tank..."
    def __str__(self): # string representation of the object
            return f"{self.year} {self.make} {self.model}"
    def __repr__(self): # representation of the object
            return f"Car(make='{self.make}', model='{self.model}', year={self.year})"
    def __del__(self): # destructor
            print(f"Car {self.make} {self.model} is being deleted.")
def __eq__(self, other): # equality operator
            return self.make == other.make and self.model == other.model and self.year == other.year
    def __ne__(self, other): # inequality operator
            return not self.__eq__(other)
    def __lt__(self, other): # less than operator
            return self.year < other.year
    def __le__(self, other): # less than or equal to operator
            return self.year <= other.year
    def __gt__(self, other): # greater than operator
            return self.year > other.year
    def __ge__(self, other): # greater than or equal to operator
            return self.year >= other.year
    def __add__(self, other): # addition operator
            return self.year + other.year
    def __sub__(self, other): # subtraction operator
            return self.year - other.year
    def __mul__(self, other): # multiplication operator
            return self.year * other.year
    def __truediv__(self, other): # division operator
            return self.year / other.year
    def __floordiv__(self, other): # floor division operator
            return self.year // other.year
    def __mod__(self, other): # modulus operator
            return self.year % other.year
    def __pow__(self, other): # power operator
            return self.year ** other.year
    def __and__(self, other): # bitwise and operator
            return self.year & other.year
    def __or__(self, other): # bitwise or operator
            return self.year | other.year
    def __xor__(self, other): # bitwise xor operator
            return self.year ^ other.year
    def __invert__(self): # bitwise not operator
            return ~self.year
    def __len__(self): # length operator
            return len(self.make) + len(self.model) + len(str(self.year))
    def __contains__(self, item): # contains operator
            return item in self.make or item in self.model or item in str(self.year)
    def __getitem__(self, key): # get item operator
        if key == 'make':
            return self.make
        elif key == 'model':
            return self.model
        elif key == 'year':
            return self.year
        else:
                raise KeyError(f"'{key}' not found in car object.")
    def __setitem__(self, key, value): # set item operator
        if key == 'make':
           self.make = value
        elif key == 'model':
            self.model = value
        elif key == 'year':
            self.year = value
        else:
                raise KeyError(f"'{key}' not found in car object.")
    def __delitem__(self, key): # delete item operator
        if key == 'make':
            del self.make
        elif key == 'model':
                del self.model
            elif key == 'year':
                del self.year
            else:
                raise KeyError(f"'{key}' not found in car object.")
        def __call__(self, *args, **kwargs): # call operator
            return f"Car {self.make} {self.model} is being called with arguments: {args} and keyword arguments: {kwargs}."
        def __iter__(self):# iterator operator
            self._iter_index = 0
            return self
        def __next__(self): # next operator
            if self._iter_index < len(self.make):
                result = self.make[self._iter_index]
                self._iter_index += 1
                return result
            else:
                raise StopIteration
        def __reversed__(self):
            self._iter_index = len(self.make) - 1
            return self
        def __next__(self):
            if self._iter_index >= 0:
                result = self.make[self._iter_index]
                self._iter_index -= 1
                return result
            else:
                raise StopIteration
        def __hash__(self):# hash operator
            return hash((self.make, self.model, self.year))
        def __bool__(self): # boolean operator
            return bool(self.make) and bool(self.model) and bool(self.year)
        def __format__(self, format_spec): # format operator
            return f"{self.make} {self.model} ({self.year})".format(format_spec)
        def __sizeof__(self): # size operator
            return self.__sizeof__()
        def __dir__(self): # dir operator
            return dir(self)
        def __doc__(self): # doc operator
            return self.__doc_

car1 = car('Toyota', 'Camry', 2020) # create an object of class make
car1.display() # call the display method of object make1
car1.update_odometer(100)# update the odometer
car1.increment_odometer(50) # increment the odometer
car1.fill_gas_tank() # fill the gas tank
car1.read_odometer() # read the odometer
print(make1.__hash__()) # hash the object
print(make1.__dir__()) # get the directory of the object
#print(make1.__doc__()) # get the docstring of the object
print(make1.__sizeof__()) # get the size of the object
print(make1.__str__()) # get the string representation of the object
print(make1.__repr__()) # get the representation of the object
#print(make1.__bool__()) # get the boolean value of the object
#print(make1.__format__()) # get the format of the object"""

