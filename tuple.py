my_tuple = (1,2,3,4,5)
print(my_tuple[True]) #2

my_tuple = (1,2,3,4,5)
print(my_tuple[1]) #2

print(isinstance(True, int)) #True
print(isinstance(False, int)) #True

another_tuple = ('apple', 'banana', 'cherry')
y = enumerate(another_tuple)

a = ("John", "Charles", "Mike")
b = ("Jenny", "Christy", "Monica")
x = zip(a,b)
print(x)