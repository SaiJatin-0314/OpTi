import numpy as np

ages = np.array([[21,20,19,17,16,30],
                 [22,39,27,18,19,54]])

teen = ages[ages<25]
adult = ages[(ages >= 25) & (ages <50) ]
gramps = ages[ages >= 50]

print(teen)
print(adult)
print(gramps)

adults = np.where( ages >= 25, ages, 0)
print(adult)