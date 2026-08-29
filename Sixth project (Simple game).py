break_loop_one = True
break_loop_two = True
while break_loop_one:
    print("Your target is to break the gate where the villian lives")
    hero_name = input("What is your hero's name?  ").capitalize()
    break_loop_two = True
    while break_loop_two:
        stamina = input("What is your hero's stamina?  ")
        if stamina.isdigit():
            stamina = int(stamina)
            gate_health = 100
            if stamina <= 50 and stamina > 0:
                print (f"\n\n\nGate's health is {gate_health}\n{hero_name}'s stamina is {stamina}.")
                while True:
                    if stamina > 0:
                        if gate_health > 0:
                            choice = input(f"\n\n\nChoose: \n1:Attack \n2:Force Attack \n3:Rest\n\nChoose:   ")
                            if choice.isdigit():
                                choice = int(choice)
                                if choice in range(1,4):
                                    if choice == 1:
                                        stamina -= 15
                                        gate_health -= 20
                                        if gate_health < 0:
                                            gate_health = 0
                                        print(f"\n\n{hero_name}'s stamina is {stamina}")
                                        print(f"Gate Health is {gate_health}")
                                        continue
                                    elif choice == 2:
                                        stamina -= 25
                                        gate_health -= 45
                                        if gate_health < 0:
                                            gate_health = 0
                                        print(f"\n\n{hero_name}'s stamina is {stamina}")
                                        print(f"Gate Health is {gate_health}")
                                        continue
                                    elif choice == 3:
                                        stamina += 20
                                        if stamina > 50:
                                            stamina = 50
                                            print(f"\n\n{hero_name}'s stamina is {stamina}")
                                            print(f"Gate Health is {gate_health}")
                                            continue
                                        else:
                                            print(f"\n\nStamina is {stamina}")
                                            print(f"Gate Health is {gate_health}")
                                            continue
                            


                                else:
                                    print("Choose between 1 and 3")

                            else:
                                print("Invalid Input")
                        else:
                            print("Game Won Congratulations!")
                            y = input("Wanna go again? (Yes/No)  ")
                            if y.lower() == "yes":
                                break_loop_two = False
                                break
                            else:
                                break_loop_one = False
                                break_loop_two = False
                                break
                    else:
                        z = input("Game Lost Wanna go again? (Yes/No)  ")
                        if z.lower() == "yes":
                            break_loop_two = False
                            break
                        else:
                            break_loop_one = False
                            break_loop_two = False
                            break
            else:
                    print("Stamina should be from 1 to 50")
                    continue
        else:
                print("Invalid Input")
                continue