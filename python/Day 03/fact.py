def main() :
    num = int(input("enter a number: "))
    fvalue = fact(num)
    print(fvalue)

def fact(n) :
    while n> 1:
        return n*fact(n-1)

    if n == 1:
        return 1

main()