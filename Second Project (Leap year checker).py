while True:
    year = input("Gimme a Year:  ")
    if year.isdigit():
        year = int(year)
        if (year % 4 == 0 and year % 100 != 0) or year % 400 == 0:
            print("The year is a leap year")
        else:
            print("The year is not a leap year")
    else:
        print("Invalid Year")
    y = input("Wanna try again? (Yes/No):  ")
    if y.lower() == "yes":
        continue
    else:
        break
