names = ("jatin","dk","rohan","dubey")
print(names[0])

person = (("jatin",21,"CSM"),("dk",19,"CSM"),("Rohan",20,"CSE"),("dubey",21,"MCT"))
person0,person1,person2,person3 = person
name,age,branch = person0

print(person[0])
print(person[0][2])
print(person[2][1])

print(name)

num = (10,20)
a,b = num
a,b = b,a 
print(b)
print(a)

numbers = (10, 20, 30, 40, 50)

print(numbers[0])
print(numbers[-1])
print(numbers[1:4])