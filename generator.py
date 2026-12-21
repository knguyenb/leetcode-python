#generators are funcions that can pause and resume their execution, when called it returns a generator object (iterator)

def my_generator():
    yield 1
    yield 2
    yield 3

for value in my_generator():
    print(value)

def count_up_to(n):
    count = 1
    while count <= n:
        yield count 
        count += 1

for num in count_up_to(5):
    print(num)

#unlike return, which terminates the function, yield pauses it and can be called multiple times
#generators are memory-efficient as they generate values on-the-fly instead of storing everything in memory

def large_sequence(n):
    for i in range(n):
        yield i

#this doesnt create a million numbers in memory
gen = large_sequence(1000000)
print(next(gen))
print(next(gen))
print(next(gen))

def simple_gen():
    yield "Emil"
    yield "Tobias"
    yield "Linus"

gen = simple_gen()
print(next(gen))
print(next(gen))
print(next(gen))

#creates a list
list_comp = [x*x for x in range[5]]
print(list_comp)

#generator expression - creates a generator
gen_exp = {x * x for x in range(5)}
print(gen_exp)
print(list(gen_exp))

#calculate the sum of squares without creating a list 
total = sum(x * x for x in range(10))
print(total)

def fibonacci():
    a,b = 0,1
    while True:
        yield a
        a,b = b, a + b

#get the first 100 fibonacci numbers
gen = fibonacci()
for _ in range(100):
    print(next(gen))

def echo_generator():
    while True:
        received = yield
        print("Receoived:", received)

gen = echo_generator()
next(gen) #prime the generator
gen.send("Hello")
gen.send("World")

def my_gen():
    try:
        yield 1
        yield 2
        yield 3
    finally:
        print("Generator closed")

gen = my_gen()
print(next(gen))
gen.close()

#brocode example
def counting_to(n):
    numbers = []
    count = 1
    while count <= n:
        yield count
    return numbers

number = int(input("Enter a number to count to: "))

for n in count_up_to(number):
    print(n)


