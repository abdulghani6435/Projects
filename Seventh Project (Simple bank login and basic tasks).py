import sys
third_loop = True
second_loop = True
fourth_loop = True
fifth_loop = True
sixth_loop = True
def restart():
    while True:
        x = input("Wanna go again? (Yes/No)  ")
        if x.strip().lower() == "yes":
            return True
        elif x.strip().lower() == "no":
            return False
        else:
            print("Invalid Input")
            continue
def check_is_digit(x):
    return (x.isdigit())
statement = ""
while second_loop:
    pin = 8640
    bal = 20000.79
    attempts = 0
    while True:
        attempt = (input("Enter your pin:  "))
        if attempt.isdigit() and len(attempt) == 4:
            attempt = int(attempt)
            if attempt != pin:
                attempts += 1
                if attempts == 3:
                    print("Wrong Pin! You cannot try again")
                    second_loop = False
                    break
                else:
                    print("Sorry wrong pin try again!")
                    continue
            else:
                print("\n\n\n\n\n\nYou successfully logged in!")
                while third_loop:
                    print("\n\n\n\n\nChoose One:\n1: Check Balance\n2: Deposit\n3: Withdraw\n4: View Mini-Statement\n5: Logout") 
                    choice = input("Choose:  ") 
                    if choice.isdigit():
                        choice = int(choice)
                        if choice == 1:
                            print(f"Your balance is {bal}.")
                        elif choice == 2:
                            while fourth_loop:
                                deposit = input("How much do you want to deposit:  ")
                                if check_is_digit(deposit) == True:
                                    deposit = float(deposit)
                                    if deposit > 0:
                                        bal += deposit
                                        statement += f"\n- Deposited {deposit}"
                                        print(f"Successfully deposited {deposit} in your account.")
                                        print(f"Your new balance is {bal}.")
                                        if restart() == True:
                                            break
                                        else:
                                            sys.exit()
                                            
                                        
                                        
                                    else:
                                        print("Cannot Deposit This amount")
                                        continue
                                else:
                                    print("Invalid Input")
                                    continue
                        elif choice == 3:
                            while fifth_loop:
                                withdraw = input("How much do you want to withdraw:  ")
                                if check_is_digit(withdraw) == True:
                                    withdraw = float(withdraw)
                                    if withdraw > bal or withdraw < 1:
                                        print("The Rules are:\n1: Cannot Withdraw more than you have.\n2: Withdraw Amount must be positive,")
                                    else:
                                        bal -= withdraw
                                        statement += f"\n- Withdrew: {withdraw}"
                                        print(f"Successfully withdrew {withdraw} from your account.")
                                        print(f"Your new balance is {bal}.")
                                        if restart() == True:
                                            break
                                        else:
                                            sys.exit()
                                        
                                            
                                            
                                else:
                                    print("Invalid Input")
                                    continue
                        elif choice == 4:
                            if statement == "":
                                print("There are no Transacctions yet!")
                            else:
                                print(statement)
                                if restart() == True:
                                    continue
                                else:
                                    sys.exit()
                        
                        elif choice == 5:
                            attempts = 0            
                            break
                        else:
                            print("Choose between 1 and 5.")
                            continue 
                    else:
                        print("Invalid Input")
                        continue

        else:
            print("Password Must be 4 digits and an integer.")
            continue