word = input("Give a word to encrypt (or 'exit'):  ")
encrypted_word = ""
if word.lower() != "exit":
    number = (input("Give a number:  "))
    if number.isdigit():
        number = int(number)
        for i in word:
            x = ord(i) + number
            y = chr(x) 
            encrypted_word += y
        print (f"Encrypted word is ({encrypted_word}) and shift number is {number}.")
    else:
        print("Invalid Input")