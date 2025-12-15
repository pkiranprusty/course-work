class Employee:
    def __init__(self, empID, name, monthly_salary, bonus_rate):
        self.empID = empID
        self.name = name
        self.monthly_salary = monthly_salary
        self.bonus_rate = bonus_rate
    
    def get_annual_bonus(self):
        annual_bonus = round((self.monthly_salary * 12 * self.bonus_rate) / 100, 2)
        return annual_bonus
    
    def get_total_compensation(self):
        total_annual_salary = round((self.monthly_salary * 12) + self.get_annual_bonus(), 2)
        return total_annual_salary
    
    def __str__(self):
        return f"{self.__class__.__name__}[ID: {self.empID}, Name: {self.name}]"