letters = ['a','b','c']
letters_copy = letters.copy()
letters.pop()
letters_copy.append('x')
print('Original',letters)
print('Copy',letters_copy)