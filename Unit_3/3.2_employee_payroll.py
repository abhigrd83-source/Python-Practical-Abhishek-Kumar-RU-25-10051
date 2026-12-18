# Name: Abhishek Kumar
# ERP/Roll Number: RU-25-10051
# Unit: 3
# Question: 3.2 - University Employee & Payroll System

class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        return f"{self.emp_id} | {self.name} | {self.department}"


class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra, da, bonus):
        super().__init__(emp_id, name, department, base_salary)
        self.hra = hra
        self.da = da
        self.bonus = bonus

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked


class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_factor):
        super().__init__(emp_id, name, department, 0)
        self.stipend = stipend
        self.attendance_factor = attendance_factor

    def calculate_salary(self):
        return self.stipend * self.attendance_factor


employees = [
    FullTimeEmployee("E01", "Aman", "IT", 30000, 5000, 3000, 2000),
    PartTimeEmployee("E02", "Riya", "HR", 300, 40),
    Intern("E03", "Karan", "IT", 10000, 0.90)
]

total_expenditure = 0
print("========== MONTHLY PAYROLL REPORT ==========")
for employee in employees:
    salary = employee.calculate_salary()  # Polymorphic method call
    total_expenditure += salary
    print(employee.display_info(), "| Monthly salary: Rs.", round(salary, 2))

print("Total monthly expenditure: Rs.", round(total_expenditure, 2))
