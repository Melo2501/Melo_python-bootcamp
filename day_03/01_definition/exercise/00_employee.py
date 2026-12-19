from os import name


class Employee:

    def __init__(self, name, employee_id):
        self.name = name
        self.task = []
        self.employee_id = employee_id
        print(self.name, self.employee_id)

    def __str__(self):
        return f"Employee{self.name} with tasks:{self.task}"

    def work(self, task):
        self.task.append(task)
        return f"{self.name} is working on {task}"

employee = Employee("Richard", "E001")
employee1 = Employee ("Jelly", "E002")
employee2 = Employee(input("Please enter your name:"), input("Please enter your ID number:"))
employee2.work("Slides")

print(employee.__dict__, employee1.__dict__, employee2.__dict__)