from employee_data import Employee

emp = Employee("TD101", "Virat", "IT",34000, 3200, 1000)

assert emp.calc_net_salary() == 36200, "Net salary calculation failed!"

print("Net salary calculation test passed successfully!")