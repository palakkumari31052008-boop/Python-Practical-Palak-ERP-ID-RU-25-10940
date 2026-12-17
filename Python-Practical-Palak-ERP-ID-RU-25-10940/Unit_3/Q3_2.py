# Name: Palak Kumari
# ERP ID : RU-25-10940
# Unit: 3
# Question Number: 3.2

class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = float(base_salary)

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        print(f"{self.emp_id:<8} {self.name:<15} {self.department:<15} Rs. {self.calculate_salary():.2f}")

class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra, da, bonus):
        super().__init__(emp_id, name, department, base_salary)
        self.hra = float(hra)
        self.da = float(da)
        self.bonus = float(bonus)

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus

class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate = float(hourly_rate)
        self.hours_worked = float(hours_worked)

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked

class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_factor):
        super().__init__(emp_id, name, department, 0)
        self.stipend = float(stipend)
        self.attendance_factor = float(attendance_factor)

    def calculate_salary(self):
        return self.stipend * self.attendance_factor

employees = []

while True:
    print("\n1.Full-time employee  2.Part-time employee  3.Intern  4.Payroll report  0.Exit")
    choice = input("Choose: ")
    if choice == "0":
        break

    if choice in ("1", "2", "3"):
        emp_id = input("Employee ID: ")
        name = input("Name: ")
        department = input("Department: ")

        if choice == "1":
            salary = float(input("Base salary: "))
            hra = float(input("HRA: "))
            da = float(input("DA: "))
            bonus = float(input("Bonus: "))
            employees.append(FullTimeEmployee(emp_id, name, department, salary, hra, da, bonus))
        elif choice == "2":
            rate = float(input("Hourly rate: "))
            hours = float(input("Hours worked: "))
            employees.append(PartTimeEmployee(emp_id, name, department, rate, hours))
        else:
            stipend = float(input("Fixed stipend: "))
            factor = float(input("Attendance factor (0 to 1): "))
            if not 0 <= factor <= 1:
                print("Attendance factor must be between 0 and 1.")
                continue
            employees.append(Intern(emp_id, name, department, stipend, factor))
        print("Employee added.")
    elif choice == "4":
        print("\n----- MONTHLY PAYROLL REPORT -----")
        print(f"{'ID':<8} {'Name':<15} {'Department':<15} Salary")
        total = 0
        for employee in employees:
            employee.display_info()
            total += employee.calculate_salary()
        print("Total monthly expenditure: Rs.", round(total, 2))
    else:
        print("Invalid choice.")

print("Payroll application closed.")
