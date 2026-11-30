vec_a = [1 , 3] #2d vector into 1d array
vec_b = [2, 4]
var = 10


def add_vectors(a , b):
    new_vec =[]
    for i in range(len(a)):
        val = a[i] + b[i]
        new_vec.append(val)
    return new_vec

def dot_product(a, b):
    new_vec=0

    for i in range(len(a)):
        new_vec += a[i] * b[i]


    return new_vec


def scale_vector(a, b):
    new_vec = []
    for i in range(len(a)):
        new_vec.append( a[i] * b)
    return  new_vec

print(add_vectors(vec_a, vec_b))
print(dot_product(vec_b , vec_a))
print( scale_vector(vec_a, 2))


