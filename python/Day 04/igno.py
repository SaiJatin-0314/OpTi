def main() :
    msg=input("Enter any text:")
    msg=msg.strip().lower()
    freq(msg)

def freq(msg):
    letter_dict = {}
    for i in range (len(msg)) :
        if msg[i].isalpha() :
            if msg[i] in letter_dict :
                continue
            else :
                letter_dict[msg[i]]=msg.count(msg[i])

    for l in letter_dict :
            print(l,letter_dict[l])
def count(msg) :
    words=msg.split()
    w_count= len(words) 
    print(f"Total no of words : {w_count}")
main()