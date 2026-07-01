def main() :
    a=int(input("a="))
    b=int(input("b="))
    c=int(input("c="))
    is_max(a,b,c)

def is_max(x,y,z):
    if x>y and x>z:
        print(x)
    if y>x and y>z:
        print(y)
    if z>y and z>x:
        print(z)        

main()