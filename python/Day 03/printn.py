def main() :
    num = int(input("ENter a number : "))
    print_num(num)
    print("\n")
    print_rev(num)
    print("\n")
    print_eno(num)
    print("\n")
    print_table(num)
    print("\n")

def print_num(num):
    for i in range(1, num + 1):
        print(i)


def print_rev(num):
    for i in range(num, 0, -1):
        print(i)

def print_eno(n) :
    if n%2 == 0 :
        while n != -2 :
            print(n)
            n -= 2
    else :
        while n > 0 :
            print(n)
            n -= 2

def print_table(b) :
    for i in range(10) :
        print(b,"*",i+1,"=",b*(i+1))


main()