print("1. Celsius to Fahrenheit \n2. Fahrenheit to Celsius")
choice=int(input("Enter your choice: "))
if choice==1:
    c=float(input(" temperature in Celsius: "))
    f=(c*9/5)+32
    print(f"Fahrenheit: {f}")
elif choice==2:
    f=float(input(" temperature in Fahrenheit: "))
    c=(f-32)*5/9
    print(f"Celsius: {c}")
else:
    print("Invalid choice")
