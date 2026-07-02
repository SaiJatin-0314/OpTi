def main() :
    num=int(input("ENter a number: "))
    d =pali(num)
    print( d )

def pali(num) :
    og=num
    rev_num=0
    while num > 0 :
        rev_num = (rev_num*10) + (num%10)
        num //= 10
        print(rev_num,num)
    if rev_num == og :
        return True
    else :
        return False

main()