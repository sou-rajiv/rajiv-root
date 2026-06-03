# This class imports employee class , creates company class with list of employeess and  
# each employee calculate monthly salary add ito company class list.
# Company class to Employee is "Has a" relationship. Company has a list of employees.

from employee import Employee
# emplyee is the file name and Employee is the class name in that file.

class Company:
    def __init__(self):
        self.emplyees = []
# Company has list of employees

    def add_employee(self, employee):
        self.emplyees.append(employee)
# add_employee is the method to add employee to the company class list. 


    def display_employes(self):
        print("Employees in the company:")
        for i in self.emplyees:
                ##print(i.fistname, i.lastname , "Monthly Salary: ", i.calculare_montly_salary())
                # Format the 65833.33333333 to 65833.33 using f-string formatting.
                print(f"{i.fistname} {i.lastname} - Monthly Salary: ${i.calculare_montly_salary():.2f})")

        print("-----------------------")


def main():
    company = Company()
    emp1 = Employee("Neetha", "Sumdaram", 600000)
    emp2 = Employee("Parinitha", "Sahoo", 790000)

    company.add_employee(emp1)  
    company.add_employee(emp2)

   ## print("Employees in the company:" + company.employees)
   # dispalying employee names in the company using display_employes method.
    company.display_employes()


main()    

