class Person :
    def __init__(self , emp_name):
        self.emp_name = emp_name 

    def display_employee_details(self) :
        print("employee name :" , self.emp_name)

class Employee(Person) :
    def __init__(self ,emp_id , emp_name , department , salary , allowance , deduction  ):

        super().__init__(emp_name)

        self.emp_id = emp_id
        self.department = department
        self.salary = salary
        self.allowance = allowance
        self.deduction = deduction

    def calc_net_salary(self) :
        return self.salary + self.allowance - self.deduction

    def display_employee_details(self) :
        print("\n employee details ")
        print("employee id :" , self.emp_id )
        print("employee name :" , self.emp_name)
        print("department name  :", self.department )
        print(f"salary amount : ₹{self.salary:,.2f} ")
        print(f"allowance amount : ₹{self.allowance:,.2f}" )
        print(f"deduction amount : ₹{self.deduction:,.2f}")

        
