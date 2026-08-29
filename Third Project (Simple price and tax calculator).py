item = input("What did u buy?  ").capitalize()
price = float(input("How much did it cost?  "))
quantity = int(input("How many did u buy?  "))
if quantity > 1:
    item = f"{item}s"

subtotal = quantity * price
tax = 5
tax_price = (tax/100) * subtotal
total = subtotal + tax_price

print(f"You bought {quantity} {item} for {subtotal} and after a tax of {tax} percent, they are a total of {total}.")