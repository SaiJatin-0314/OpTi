def main() :
    password = input("ENter Password : ")
    check_pass(password)

def check_pass(password) :
    if len(password)>=8 :
        if count_upper(password)>=1:
            if count_lower(password)>=1:
                if count_digit(password)>=1:
                    if count_spec(password)>=1:
                        print("strong password")
    else :
        print("weak password")

def count_upper(password) :
    count=0
    for l in password :
        if l.isupper() :
            count +=1
    return count
def count_lower(password) :
    count=0
    for l in password :
        if l.islower() :
            count +=1
    return count
def count_digit(password) :
    count=0
    for l in password :
        if l.isdigit() :
            count +=1
    return count
def count_spec(password) :
    count=0
    for l in password :
        if l.isalnum() :
            count +=1
    return (len(password)-count)

main()