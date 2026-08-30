user = {'id' : 1,
        'Age' : 20,
        'City' : 'Hyd' 
}
print(user['City'])
#print(user['Name'])
print(user.get('Name'))
print(user.get('Name', "unknown"))

print("Age" in user)

print(user.keys())
print(user.values())
print(user.items())

#loop
for u in user :
    print(u," : ",user[u])

for key,value in user.items() :
    print(key, value)

user["Name"] = "Jatin"
user["Age"] = 21
user.update({"Age" : 21 , "City" : "Mumbai"})

print(user)

user.pop("id")
user.pop("Salary","unknown")
user.popitem() #last item
print(user)