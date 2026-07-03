name=input("Enter name: ")
i=0
j=1
print(name)
while i< len(name) :
    print(name[i])
    i += 1
print(name[::-1])
while j<= len(name) :
    print(name[len(name)-j])
    j += 1
