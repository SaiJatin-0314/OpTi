# asking user the name
name = input("Whats your name? ")

# Remove whitespaces from the name and capitalize
name = name.strip().capitalize()

#name=input("Whats your name? ").strip().capitalize()

#title case
Tname = name.title()

# saying hello to user
print("Hello,", end=" ")
print(name) 

# using ,
print("Hello,", name, sep="::")

# concatenation
print("Hello,"+ name)

# fstring
print(f"Hello, {Tname}") 