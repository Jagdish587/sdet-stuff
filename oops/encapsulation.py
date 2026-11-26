class Employee:

    def __init__(self):
        self.name = "Rahul"       # Public
        self._salary = 50000      # Protected
        self.__password = "abc123" # Private

    def display(self):
        print("Name:", self.name)
        print("Salary:", self._salary)
        print("Password:", self.__password)


emp = Employee()

# Accessing variables
print(emp.name)
print(emp._salary)

# Private variable through method
emp.display()

# This will cause AttributeError
print(emp.__password)


#########
class Parent:
    def __init__(self):
        self.name = "Rahul"        # Public
        self._age = 25             # Protected
        self.__salary = 50000      # Private


class Child(Parent):
    def display(self):
        print("Name:", self.name)
        print("Age:", self._age)
        print("Salary:", self.__salary) # error here


obj = Child()
obj.display()



#### correct behaviour
class Parent:
    def __init__(self):
        self.name = "Rahul"        # Public
        self._age = 25             # Protected
        self.__salary = 50000      # Private


class Child(Parent):
    def display(self):
        print("Name:", self.name)
        print("Age:", self._age)
        print("Salary:", self.__salary)


obj = Child()
obj.display()