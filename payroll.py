from employee import Employee
class Payroll:
    def __init__(self):
        self.employees = []
    
    def add_employee(self, emp):
        self.employees.append(emp) 
    
    def calculate_total_payroll(self):
        total_payroll = 0
        for emp in self.employees:
            total_payroll = round(total_payroll + emp.get_total_compensation(), 2)
        return total_payroll
    
    def display_summary(self):
        print ("=== Payroll Summary ===")
        for emp in self.employees:
            emp.__str__()
            print (f"Annual Bonus: {emp.get_annual_bonus()}")
            print (f"Total Compensation: {emp.get_total_compensation()}")
        print (f"Total Payroll: {self.calculate_total_payroll()}")
