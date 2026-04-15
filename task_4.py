class EmployeeSalary:
    hourly_payment = 400
    
    def __init__(self, name, rest_days=None, hours = None, email = None):
        self.name = name
        self.rest_days = rest_days
        self.hours = hours        
        self.email = email
    @classmethod
    def get_hours(cls, name, rest_days=None, hours=None, email=None):
        if hours is None:
            hours = (7 - rest_days) * 8
        return cls(name, rest_days, hours, email)


    @classmethod
    def get_email(cls, name, rest_days=None, hours=None, email=None):
        if email is None:
            email = f"{name}@email.com"
        return cls(name, rest_days, hours, email)
    
    @classmethod
    def set_hourly_payment(cls, payment):
        cls.hourly_payment = payment


    def salary(self):
        return self.hours * EmployeeSalary.hourly_payment
    
employee1 = EmployeeSalary.get_hours(name = "Иван",hours = 16, rest_days = 3)
print(f'имя:{employee1.name}, время:{employee1.hours}, зарплата:{employee1.salary()}, выходные:{employee1.rest_days}')
employee2 = EmployeeSalary.get_hours(name = "Фёдр", rest_days = 3)
print(f'имя:{employee2.name}, время:{employee2.hours}, зарплата:{employee2.salary()}, выходные:{employee2.rest_days}')
employee3 = EmployeeSalary.get_email(name = "Николай")
print(f'имя:{employee3.name},почта:{employee3.email}')
EmployeeSalary.set_hourly_payment(500)
print(EmployeeSalary.hourly_payment)