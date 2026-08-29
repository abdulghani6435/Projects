word = input("Give a word to decrypt (or 'exit'):  ")
decrypted_word = ""
if word.lower() != "exit":
    number = (input("What is your shift number:  "))
    if number.isdigit():
        number = int(number)
        for i in word:
            y = ord(i) - number
            x = chr(y)
            decrypted_word += x
        print(decrypted_word)
    else:
        print("Invalid Input")