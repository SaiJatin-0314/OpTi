x = float(input("ENter a number : "))
y = float(input("ENter a number : "))
print("1. Sum \n 2. Sub \n 3.Mul \n 4.Div")
choice=int(input("Choose the operation : "))
if choice ==1:
    print(f"Sum : {round(x+y)}")
elif choice ==2:
    print(f"Sub : {round(x-y)}")
elif choice ==3:
    print(f"Mul : {round(x*y)}")    
elif choice ==4:
    print(f"Div : {round(x/y)}")
else:
    print("Invalid choice")