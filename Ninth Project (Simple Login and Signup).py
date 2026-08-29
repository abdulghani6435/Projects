first_loop = True
second_loop = True
upper = 0
lower = 0
digits = 0
spchar = 0
sec_score = 0
user_db = "admin:hydra123,ghaniii_35:abdulghani6435!!,alex:water99,"
print("Choose:\n1: Login\n2: Signup")
choice = input("Choose:  ")
if choice == "1":
    while first_loop:
        un = input("Whats your username:  ")
        pw = input("Whats your password:  ")
        data = f"{un}:{pw},"
        if data in user_db:
            print("Successful Log In!")
            break
        else:
            print("Invalid Credentials!")
            continue
elif choice == "2":
    while second_loop:
        new_us = input("Create your username:  ")
        if f"{new_us}:" in user_db:
            print("Username already exists! Try a different one!")
            continue
        else:
            new_pw = input("Whats your passsword:  ")
            length = len(new_pw)
            for i in new_pw:
                if i.isupper():
                    upper += 1
                elif i.islower():
                    lower += 1
                elif i.isdigit():
                    digits += 1
                elif not i.isdigit() and not i.isalpha():
                    spchar += 1 
            if length >= 8:
                sec_score += 1
            if upper >= 1:
                sec_score += 1
            if lower >= 1:
                sec_score += 1
            if digits >= 1:
                sec_score += 1
            if spchar >= 1:
                sec_score += 1
            print(f"Your password is {new_pw} and its security score is {sec_score} out of 5.")
            user_db +=f"{new_us}:{new_pw},"
            print("Successful Signup!")
            break
else:
    print("Invalid Input!")