class Employee:
    def __init__(self, name, position, salary):
        self.name = name
        self.position = position
        self.salary = salary

    def get_info(self):
        return f"{self.name} | {self.position} | {self.salary}"

    def increase_salary(self, percent):
        self.salary += self.salary * percent / 100
        print(f"{self.name} maoshi oshirildi!")

    def yearly_salary(self):
        return self.salary * 12


class Company:
    def __init__(self, name):
        self.name = name
        self.employees = []

    def add_employee(self, emp):
        self.employees.append(emp)
        print(f"{emp.name} ishga qo'shildi.")

    def show_employees(self):
        print("\nXodimlar:")
        for emp in self.employees:
            print(emp.get_info())

    def total_salary(self):
        total = 0
        for emp in self.employees:
            total += emp.salary
        print("Umumiy oylik:", total)

    def highest_salary(self):
        max_emp = self.employees[0]
        for emp in self.employees:
            if emp.salary > max_emp.salary:
                max_emp = emp
        print("Eng katta oylik:", max_emp.get_info())


def run_company():
    company = Company("Tech Company")

    e1 = Employee("Ali", "Programmer", 5000)
    e2 = Employee("Vali", "Designer", 4000)
    e3 = Employee("Sami", "Manager", 7000)

    company.add_employee(e1)
    company.add_employee(e2)
    company.add_employee(e3)

    company.show_employees()

    e1.increase_salary(10)

    company.total_salary()
    company.highest_salary()


run_company()
