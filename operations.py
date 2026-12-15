from employee_data import Employee
from file_handler import save_employees , read_employees , update_file
from validation import get_validation_amount
from custom_exception import Duplicate_employee_error 

def add_emp() :
    print("\nplease enter the employee details")
    while True :
        try : 
            
            emp_id = input("enter the emp_id :")
            check_duplicate_id(emp_id)
            break

        except Duplicate_employee_error as error :
            print(error)
            print("\n please enter a another employee id ")

    emp_name = input("enter the employee name :")
    department = input("enter the department name : ")
    salary = get_validation_amount("enter the salary amount : ")
    allowance = get_validation_amount("enter the allowance amount : ")
    deduction = get_validation_amount("enter the deduction amount : ")

    emp = Employee(emp_id ,emp_name , department , salary , allowance , deduction)

    
    emp.display_employee_details()
        
    save_employees(emp)
    
    print("\nemployee details collected successfully")

def check_duplicate_id(emp_id) :
    employee_6 = read_employees()

    for i in employee_6 :
        if i.emp_id.strip() == emp_id.strip() :

            raise Duplicate_employee_error("This employee id already exist!..") 


def view_employees() :

    employee1 = read_employees()
    employee1.sort(key = lambda i : i.emp_name.strip().lower())

    if len(employee1) == 0 :
        print("their is no records")
        return

    print("=======All employee records=======")

    for i in range(len(employee1)) :
        print("Employee No :" ,i + 1)
        employee1[i].display_employee_details()

        print("====================================")

    print("the total number of employees is : ", len(employee1))

def search_employee() :

    search_id = input("enter the Employee id to search :").strip()

    employee2 = read_employees()

    for i in  employee2 :
        if i.emp_id.strip()==search_id :
            print("\nemployee found!")
            i.display_employee_details()
            return

    print("invalid employee id or employee not found !") 

def update_employee() :

     update_id = input("enter the Employee id for updation")

     employee3 = read_employees()

     for i in employee3 :
         if i.emp_id.strip() == update_id :
             
             print("\nemployee details found")
             i.display_employee_details()

             print("\nplease enter  the new employee details : ")

             i.emp_name = input("enter the employee name :")
             i.department = input("enter the department name : ")
             i.salary = get_validation_amount("enter the salary amount : ")
             i.allowance = get_validation_amount("enter the allowance amount : ")
             i.deduction = get_validation_amount("enter the duction amount : ")

             update_file(employee3)

             i.display_employee_details()

             print("\n employee details updated")

             return

         print("\n invalid emp_id entered  ")

def delete_employee() :

    delete_id = input("enter the employee id to delete : ").strip()

    employee_4 = read_employees()

    for i in employee_4 :

        if i.emp_id.strip() == delete_id :
            print("the employee is found")

            i.display_employee_details()

            confirmation = input("\nare you sure you want to delete this employee record (yes/no) :")

            if confirmation.strip() == "yes" :
                employee_4.remove(i)

                update_file(employee_4)

                print("\nthe employee record has been deleted!")

            else :
                print("the deletion of employee record has been cancelled")    

            return
       
    print("you have entered a invalid employee id ")

def net_salary() :
    
    employee_5 = read_employees()

    net_id = input("enter the employee id of whom you want to see the net salary :")

    for i in employee_5 :
        
        if i.emp_id.strip() == net_id :
            
            print("\nemployee found")

            i.display_employee_details()

            print(f"\n the net salary of {i.emp_name} is , ₹{i.calc_net_salary():,.2f}")

            return

    print("you have entered a invalid emp_id")



 
             

    


    

   
