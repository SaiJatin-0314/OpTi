def main() :
    number = get_numner()
    meow(number)

def get_numner() :
    while True :
        n = int (input("Enter number : "))
        if n>0 :
            break
    return n

def meow(n) :
    for _ in range (n) :
        print("meow")

main()