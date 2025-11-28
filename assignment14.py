import numpy as np

n = int(input("Enter number of elements: "))
arr = np.arange(1, n + 1)
print("Array:", arr)

r, c = map(int, input("Enter rows and columns for reshape: ").split())
print("Reshaped:\n", arr.reshape(r, c))

r2, c2 = map(int, input("Enter rows and columns for resize: ").split())
print("Resized:\n", np.resize(arr, (r2, c2)))

start, end, num = map(int, input("Enter start, end, and count for linspace: ").split())
print("Linspace:\n", np.linspace(start, end, num))

size = int(input("Enter size of identity matrix: "))
print("Identity:\n", np.eye(size))

r3, c3 = map(int, input("Enter rows and columns for ones array: ").split())
print("Ones:\n", np.ones((r3, c3)))
