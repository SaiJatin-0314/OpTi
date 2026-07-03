def main() :
    word_1=input("ENter a word : ")
    print(word_1)
    word_2=input("ENter another word : ")
    print(word_2)
    dict_1 = dih(word_1)
    dict_2 = dih(word_2)

    if dict_1 == dict_2 :
        print("True")
    else :
        print("False")

def dih(word) :
    dic={}
    for i in range(len(word)) :
        if word[i] in dic :
            continue
        else :
            dic[word[i]]= word.count(word[i])
    print(dic)
    return dic

main()