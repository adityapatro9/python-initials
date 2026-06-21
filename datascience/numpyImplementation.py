import numpy as np

list1 = np.array([1,2,3,4]);
list2 = np.array([2,1,0,-1]);

result = list1 + list2;
print(result);


my_list_of_lists = [[1, 2.1, 3], [4, 5, 6.6], [7, 8, 9]]
my_2d_array = np.array(my_list_of_lists,dtype=int)
print("2D Array:\n", my_2d_array)
print("Data Type of elements:", my_2d_array.dtype)
print("Array Type:\n", np.ndim(my_2d_array))

my_3d_list = [[[1,1],[2,2],[3,3]],[[4,4],[5,5],[6,6]]]
my_3d_array = np.array(my_3d_list,dtype=int)
print("2D Array:\n", my_3d_array)
print("Data Type of elements:", my_3d_array.dtype)
print("Array Type:\n", np.ndim(my_3d_array))


zero_1d = np.zeros(5,dtype=int);
print(zero_1d)

full_9 = np.full((4,5),9,dtype=int)
print(full_9)

even_num = np.arange(0,11,2,dtype=int)
print(even_num)

arr_linspace_1 = np.linspace(0, 10, 2, dtype=float)
print( arr_linspace_1)

# Create a NumPy array using np.arange() that contains all odd numbers from 1 to 15 (inclusive).
odd_array = np.arange(1,16,2,dtype=int)
print(odd_array)

# Create a NumPy array using np.linspace() that has 7 evenly spaced points between 0 and 1 (inclusive).
seven_spaced = np.linspace(0,1,7)
print(seven_spaced)

#Create a 1D array of 8 random floating-point numbers between 0 and 1 (uniform distribution).
rand_array = np.random.rand(8)
print(rand_array)

#Create a 3x3 array of random integers between 10 and 20 (inclusive of 10, exclusive of 20).
rand3D_array = np.random.randint(10,21, size=(3,3))
print(rand3D_array)

# Set a seed of your choice (e.g., 123) before creating another 2x2 array of random floats from a standard normal distribution.
np.random.seed(24)
seeded_array = np.random.randn(2,2)
print(seeded_array)

#Create a NumPy array of your choice (any method you prefer, any dimensions you like),
# and then print out all four attributes for that array: shape, ndim, size, and dtype.

my3Darray = np.random.randint(1,10,size=(3,3))
print(my3Darray)
print(my3Darray.size)
print(my3Darray.ndim)
print(my3Darray.shape)
print(my3Darray.dtype)