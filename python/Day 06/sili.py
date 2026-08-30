nums = [1, 2, 2, 3, 4, 4, 5, 5, 5]

num = set()
for i in nums :
    num.add(i)
print(num)
n=int(input("Enter any number:"))
print(n in num)
num.add(10)
num.add(20)
num.remove(3)
num.remove(5)
print(10 in num)
print(num)
word = "banana"
le = set()

for l in word :
    le.add(l)
print(le)

# num=set(nums) or le=set(word)