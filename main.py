from employee import Employee
from payroll import Payroll

def main():

    emp1 = Employee(1, 'Kiran', 5000, 20)
    emp2 = Employee(2, 'Prusty', 7000, 15)

    pr = Payroll()
    pr.add_employee(emp1)
    pr.add_employee(emp2)

    pr.display_summary()

if __name__ == "__main__":
    main()