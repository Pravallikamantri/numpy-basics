import numpy as np

numbers = [2, 12, 30, 4, 24]
arr = np.array(numbers)

print("NumPy Array:", arr)
print("Number of dimensions:", arr.ndim)
print("Total elements sum:", arr.sum())
print("Highest value:", arr.max())
print("Lowest value:", arr.min())
print("Mean value:", arr.mean())

print("Element at index 0:", arr[0])
print("Element at last index:", arr[len(arr)-1])

print("Slice from index 1 to 3:", arr[1:4])
print("Elements till index 2:", arr[:3])
print("Elements from index 2 onwards:", arr[2:])
print("Alternate elements:", arr[::2])
print("Array in reverse order:", arr[::-1])

arr[3] = 40
print("After changing element at index 3:", arr)

arr[0:2] = [5, 10]
print("After modifying first two elements:", arr)
