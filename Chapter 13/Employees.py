class Employee:
    def __init__(self, name, emp_id):
        self.name = name
        self.emp_id = emp_id

    def calculate_salary(self):
        raise NotImplementedError("This method should be overridden")


class FullTimeEmployee(Employee):
    def __init__(self, name, emp_id, monthly_salary):
        super().__init__(name, emp_id)
        self.monthly_salary = monthly_salary

    def calculate_salary(self):
        return self.monthly_salary


class PartTimeEmployee(Employee):
    def __init__(self, name, emp_id, hourly_rate, hours):
        super().__init__(name, emp_id)
        self.hourly_rate = hourly_rate
        self.hours = hours

    def calculate_salary(self):
        return self.hourly_rate * self.hours


employees = [
    FullTimeEmployee("Ali", 101, 5000),
    PartTimeEmployee("Sara", 102, 50, 80)
]

for e in employees:
    print(f"{e.name} earns {e.calculate_salary()} per month")
