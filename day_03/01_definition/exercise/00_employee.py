from os import name


class Employee:

    def __init__(self, name, employee_id):
        self.name = name
        self.employee_id = employee_id
        print(self.name, self.employee_id)

employee = Employee("Richard", "E001")
employee1 = Employee ("Jelly", "E002")
employee2 = Employee(input("Please enter your name:"), input("Please enter your ID number:"))

print(employee.__dict__, employee1.__dict__, employee2.__dict__)