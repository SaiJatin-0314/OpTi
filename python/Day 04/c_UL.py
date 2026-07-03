def main() :
    msg=input("enter any msg = ")
    msg=no_spaces(msg)
    count_upper(msg)
    count_lower(msg)

def count_upper(msg) :
    count=0
    for i in msg :
        if i.isupper() :
            count += 1
    print(f"Upper letter character = {count}")

def count_lower(msg) :
    count=0
    for i in msg.lower() :
        if i.islower() :
            count += 1
    print(f"lower letter character = {count}")

def no_spaces(msg) :
    msg=msg.replace(" ","")
    return msg
main()