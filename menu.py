from operations import (add_emp , view_employees , search_employee , update_employee , delete_employee , net_salary)
while True :
    print("\n************************************")
    print("EMPLOYEE MANAGMENT SYSTEM")
    print("****************************************")


    print("Select the option")
    print("1. Add new Employee deatails")
    print("2. View all Employee records ")
    print("3. Search for an Employee ")
    print("4. Update employee records ")
    print("5. Delete employee records ")
    print("6. Employee net salary")
    print("7. Exit the application")


    choice = input("\nPlease enter the option :")

    try :
        if choice == "1":
          add_emp()

        elif choice == "2" :
          view_employees()

        elif choice == "3" :
          search_employee()

        elif choice == "4" :
          update_employee()

        elif choice == "5" :
          delete_employee()

        elif choice == "6" :
          net_salary()

        elif choice == "7" :
          print("Thank You EXit the application")
          break;

        else :
          print("you have entered a invalid option please try again")

    except(ValueError , IndexError , OSError) as error :
      print("opertaion failed : ", error)
      print("returning to the main menu")      

    
    



    
