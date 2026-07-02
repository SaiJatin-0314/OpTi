def main() :
    num=int(input("ENter a number: "))
    s=sum_n(num)
    print(s)

def sum_n(num) :
    a=0
    while num>0 :
        a += num
        num -= 1
    return a

main()