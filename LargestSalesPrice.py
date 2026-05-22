sale1 = float(input("Enter first sales figure: "))
sale2 = float(input("Enter second sales figure: "))
sale3 = float(input("Enter third sales figure: "))

if sale1 >= sale2 and sale1 >= sale3:
    largest = sale1
elif sale2 >= sale1 and sale2 >= sale3:
    largest = sale2
else:
    largest = sale3

print("Largest sales figure is:", largest)