import math

def get_validation_amount(message) :

    while True :

        try :
            
            amount = float(input(message))
            
            if not math.isfinite(amount) :
                print("you have entered a invalid input please enter a number")

            if amount < 0 :
                print("the amount can't be negative please try again") 

            return amount   


        except ValueError :

            print("you have entered a invalid input please enter a number")    

           