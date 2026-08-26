class EmployeeSalary:
    hourly_payment = 400

    def __init__(self, name, hours=None, rest_days=0, email=None):
        self.name = name
        self.hours = hours
        self.rest_days = rest_days
        self.email = email

    @classmethod
    def get_hours(cls, name, rest_days, email):
        if cls.hours is None:
            cls.hours = (7 - rest_days) * 8
        return cls.hours

    @classmethod
    def get_email(cls, name, rest_days, email):
        if cls.email is None:
            cls.email = f"{name}@email.com"
        return cls.email

    @classmethod
    def set_hourly_payment(cls, hourly_payment):
        cls.hourly_payment = hourly_payment

    def salary(self):
        return self.hours * self.hourly_payment