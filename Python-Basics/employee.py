# This is Employee class with 3 attributes and 1 method to calculate the monthly salary.
# This Employee class and company class is to show the concept of class and object in python.

class Employee: 
    def __init__(self, fname , lname , salary):
        self.fistname = fname
        self.lastname = lname
        self.salary = salary


    def calculare_montly_salary(self):
        montly_sal =  self.salary / 12
        return montly_sal
    