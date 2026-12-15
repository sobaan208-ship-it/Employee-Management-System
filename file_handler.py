from employee_data import Employee
def save_employees(emp):

    with open("employees.txt" , "a" , encoding="utf-8") as employees_file :

        employees_file.write(
            f"\n{emp.emp_id} , {emp.emp_name} , {emp.department}, {emp.salary} , {emp.allowance} , {emp.deduction}"
        )

def read_employees() :

    Employees_list = []

    try : 
        
        with open("employees.txt" , "r" , encoding= "utf-8") as employees_file :
            
            for line in employees_file :
                
                if not line.strip() :
                    continue

                data = line.strip().split(",")

                emp1 = Employee(
                   data[0],
                   data[1],
                   data[2],
                   *map(float , data[3:6])
                )

                Employees_list.append(emp1)

    except FileNotFoundError :
        print("the employee file does not exixt")
        return []

    except ValueError :
        print("error : their is invalid salary amount")
        raise

    except IndexError :
        print("error : one of the employee records details is missing ")
        raise 

    except PermissionError :
        print("error : access denied :can't open the file")
        raise 
    
    return Employees_list

def update_file(employees) :

    with open("employees.txt" , "w" , encoding="utf-8") as employees_file :

        for emp in employees :
             
             employees_file.write(
                  f"\n{emp.emp_id} , {emp.emp_name} , {emp.department}, {emp.salary} , {emp.allowance} , {emp.deduction}"
             )


        