def main() :
    num=int(input("ENter a number: "))
    d =digits(num)
    print( d )

def digits(num) :
    i=2
    if num*num < 100 :
        return 1
    else :
        while num/10 > 10 :
            i += 1
            num /= 10
        return i

main()