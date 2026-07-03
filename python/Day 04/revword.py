def main () :
    msg=input("Enter any msg : ")
    msg_list= msg.split()
    rev(msg_list)

def rev (msg_list) :
    for msg in msg_list :
        print(msg[::-1] ,end=" ")

main()