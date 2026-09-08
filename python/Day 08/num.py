import numpy as np

array = np.array([1,2,3,4])
array = array *2
print(array.ndim)

array = np.array([['a','b','c'],
                  ['d','e','f'],
                  ['g','h','i']])
print(array)
print(array.ndim)

array = np.array([[['a','b','c'],['d','e','f'],['g','h','i']],
                  [['j','k','l'],['m','n','o'],['p','q','r']],
                  [['s','t','u'],['v','w','x'],['y','z','_']]])

print(array)
print(array.ndim)
print(array.shape)
print(array[0,0,2])

word = array[0,0,0] + array[2,0,0] + array[2,0,0]
print(word)
print(type(array))