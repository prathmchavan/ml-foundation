import numpy as np
import math as mh

# def cosin_similarity(a , b):
#     print(np.dot(a , b))
#     print(np.linalg.norm(a) , np.linalg.norm(b))
#
#     return  np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))
#
a = np.array([2,5])
b = np.array([2, 5])

# print(cosin_similarity(a , b))



def dot_product(a , b):
    val = 0
    for i in range(len(a)):
        val += a[i] * b[i]
    return val

def lengths_of_vec(a):
    var_x = 0
    # var_z =0
    for i in range(len(a)):
        var_x += a[i] **2
    return  mh.sqrt(var_x)

def cosin_similarity(a , b):
    vec_dt = dot_product(a , b)
    len_a = lengths_of_vec(a)
    len_b = lengths_of_vec(b)

    print(vec_dt , len_b , len_a)
    cos_sim =  vec_dt / (len_a * len_b)

    return  cos_sim

print(cosin_similarity(a , b))