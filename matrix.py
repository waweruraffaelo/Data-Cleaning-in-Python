import copy

original = [
    ['a','b','c'],
    ['d','e','f'],
    ['g','h','i']
]

#Assignments

copy1 = original
print(original is copy1)

# shallow copy

copy2 = original.copy()
print("Same Object?", original is copy2)
print("Shared Lists?", original[0] is copy2[0], "\n")


# Deep copy
copy3 = copy.deepcopy(original)
print("Same Object?", original is copy3)
print("Shared Lists?", original[0] is copy3[0], "\n")

# matrix_copy = copy.deepcopy(matrix)
# matrix.pop()
# matrix_copy[0].append('z')
# print('Original',matrix)
# print('Copy', matrix_copy)