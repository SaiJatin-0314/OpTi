def main() :
    msg=input("Enter any text:")
    msg=msg.strip().lower()
    count(msg) 
    
def count(msg) :
    count=total=0
    count=msg.count("a")+msg.count("e")+msg.count("i")+msg.count("o")+msg.count("u")
    print(f"vowels : {count}")    
    i=0
    for i in range(len(msg)):
        if msg[i].isalpha() == True :
            total += 1
    i += 1
    print(f"consonents : {total - count}")

main()
