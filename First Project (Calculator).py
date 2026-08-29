while True:
    z=["Add","Subtract","Multiply","Divide"]
    x=int(input("Give the First Number "))
    print(x)
    y=int(input("Give the Second Number "))
    print(f"Your numbers are {x} and {y}")
    print("What do you want to do with these numbers?")
    for item in z:
        print(item)
    c=input("Choose an operation from the list above: ")
    if c.lower()== "add":
        print(x+y)
    elif c.lower()== "subtract":
        print(x-y)
    elif c.lower()== "multiply":
        print(x*y)
    elif c.lower()== "divide":
        if y==0:
            print("You cannot divide by zero")
        else:
            print(x/y)
    q=input("Do you want to continue? (yes/no): ")
    if q.lower() in ("no", "nope", "nah", "naa"):
        break