# Keep only String Values & Convert them into UpperCase

students = {
    'Name' : 'Jatin',
    'Age' : 21, 
    'branch' : 'CSM',
    'Id' : 1
}

''' for key,value in students.items() :
    if value == str :
            print(key,value.upper()) '''

#comprehensions
user_str = {
    key : value.upper() #Expression
    for key,value in students.items() #loop 
    if isinstance(value, str) #Filter
}
print(user_str)