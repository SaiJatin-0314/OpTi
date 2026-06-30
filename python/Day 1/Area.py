print("1. Rectangle \n2. Circle")
choice=int(input("Enter your choice: "))
if choice==1:
    l=float(input("Enter length: "))
    b=float(input("Enter breadth: "))
    area=l*b
    print(f"Area of rectangle: {area}")
elif choice==2:
    r=float(input("Enter radius: "))
    area=3.14*r*r
    print(f"Area of circle: {area}")
else:
    print("Invalid choice")