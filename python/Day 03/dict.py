# using lists students = ["Jatin","DK","AJay","Siri"]
# house = ["red","blue","red","yellow"]

students = {
    "Jatin" : "red",
    "DK" : "blue",
    "Ajay" : "red",
    "Siri" : "Yellow",
}

print(students["Jatin"])
print(students["DK"])
print(students["Ajay"])
print(students["Siri"])

for s in students:
    print(s,students[s],sep=" ,")

print(students)

