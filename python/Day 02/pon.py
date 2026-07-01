def main():
    x = int(input("ENter a number: "))
    check_pon(x)
    is_even(x)
    
def check_pon(n) :
    if n>0:
        print("positive")
    elif n<0:
        print("negative")
    else:
        print("0")

def is_even(m):
    if m%2==0 :
        print("even")
    else :
        print("odd")

main()