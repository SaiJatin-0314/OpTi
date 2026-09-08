import matplotlib.pyplot as plt

hours = [1,2,3,4,5]
marks = [10,20,30,40,50]


plt.plot(hours,marks)

plt.xlabel('Hours')
plt.ylabel('Marks')
plt.title("Hours vs Marks")


plt.show()