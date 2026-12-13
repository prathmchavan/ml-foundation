#multiply 3 * 3 matrix
import numpy as np

a = np.array([[0,-2,2], [5,1,5], [1,4,1]])
b = np.array([[0,1,2], [3,4,5], [6,1,8]])

# print(a , b)
#
# print(" ")
#
# print(a.shape)
# print(a.ndim)
#
# print("")
#
# print(a * b)
# print(a @ b)
#
#

#determinant

vec_a = np.array([[2,3], [6,4]])

print(round(np.linalg.det(vec_a)))

def calculate_determinant(a):
    ad = 0
    # for i in range(len(a)):
    #     for j in range(len(a) -1 , -1 , -1):
    #         # print(a[i][j])
    #         print(a[i][j-1] * a[i+1][j])
    #         ad = ad - a[i][j-1] * a[i+1][j]
    #         print(ad)
    # return a[0][00]
    # print(a[0][0])

    # for i in range(len(a)):
    #
    #     for j in range(len(a[i])):
    #         print(a[i][i])

calculate_determinant(vec_a)