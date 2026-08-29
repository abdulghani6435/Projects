print("Choose:\n1: Make a password:\n2: Generate a random password:")
upper = 0
lower = 0
digits = 0
spchar = 0
sec_score = 0
new_word = ""
target_length = 8
first_loop = True
second_loop = True
while first_loop:
    opt = input("Choose:  ")
    if opt == "1":
        password = input("Create a password:  ")
        length = len(password)
        for i in password:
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
        print(f"Your password is {password} and its security score is {sec_score} out of 5.")
        break
    elif opt == "2":
        word = input("Whats your favourite animal:  ")
        if len(word) > 8:
            word = word[0:8]
        elif len(word) < 8:
            if len(word) < 4:
                word = word*3
                word = word[0:8]
            to_add = target_length - len(word)
            word += word[0:to_add]
        
        else:
            word = word


        while second_loop:
            number = input("Whats your favourite number:  ")
            if number.isdigit():
                number = int(number)
                for i in word:
                    new_word+=chr(ord(i)+number)

                print(f"Your random generated password is {new_word}")
                first_loop = False
                break
            else:
                print("Invalid Input")
                continue

        

    else:
        print("Invalid Input!")
        continue