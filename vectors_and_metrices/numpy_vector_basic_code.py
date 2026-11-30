import numpy as np

a = np.array([1,3])
b = np.array([4,6])


print(a * b) #vec muliplication
print(a @ b) # dot product of vec
print(a + b) # addition on  vec
print(a * 2) # scale vec
v = np.array([3, 4])
print(np.linalg.norm(v)) # magnitude -> sqrt(3*3 + 4*4) = 5.0
print(np.linalg.norm(a)) # magnitude of a -> sqrt(1*1 + 3*3) = sqrt(10)
