class Employee:

    def _init_(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        print(self.emp_id, self.name, self.department,
              self.calculate_salary())


class FullTimeEmployee(Employee):

    def calculate_salary(self):
        hra = self.base_salary * 0.20
        da = self.base_salary * 0.10
        bonus = self.base_salary * 0.05
        return self.base_salary + hra + da + bonus


class PartTimeEmployee(Employee):

    def _init_(self, emp_id, name, department, rate, hours):
        super()._init_(emp_id, name, department, 0)
        self.rate = rate
        self.hours = hours

    def calculate_salary(self):
        return self.rate * self.hours


class Intern(Employee):

    def _init_(self, emp_id, name, department, stipend, attendance):
        super()._init_(emp_id, name, department, 0)
        self.stipend = stipend
        self.attendance = attendance

    def calculate_salary(self):
        return self.stipend * self.attendance / 100


employees = []

employees.append(FullTimeEmployee(101, "Amit", "IT", 30000))
employees.append(PartTimeEmployee(102, "Rahul", "HR", 200, 80))
employees.append(Intern(103, "Ravi", "IT", 10000, 90))

total = 0

print("--- Monthly Payroll Report ---")

for emp in employees:
    emp.display_info()
    total += emp.calculate_salary()

print("Total Expenditure:", total)