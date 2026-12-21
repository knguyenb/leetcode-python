import sys
sys.setrecursionlimit(5000)

def countdown(n):
    if n <= 0:
        print("Done!")
    else:
        print(n)
        countdown(n-1)

countdown(5)

def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n-1)

print(factorial(5))

def fibonacci(n):
    if n <= 1:
        return n
    else:
        return fibonacci(n-1) + fibonacci(n-2)

print(fibonacci(7))

def sum_list(nums):
    if len(nums) == 0:
        return 0
    else:
        return nums[0] + sum_list(nums[1:])

my_list = [1,2,3,4,5,6,7,8,9,10]
print(sum_list(my_list))

def find_max(nums):
    if len(nums) == 1:
        return nums[0]
    else:
        max_of_rest = find_max(nums[1:])
        return nums[0] if nums[0] > max_of_rest else max_of_rest

print(find_max(my_list))

#define a function named to_string that converts a number 'n' to a string rep
#in a given 'base' use char set "0123456789ABCDEF"
def to_string(n, base):
    #define char set for conversion in hexdec format
    conver_tString = "0123456789ABCDEF"

    #check if number n is less than specified base
    if n < base:
        return conver_tString[n]
    else:
        #if n is greater/equal to the base, recursively call the to_string function
        #to convert the quotient (n//base) to a string and concatenate it with the remainder
        #(n % base) represented in the char set
        return to_string(n//base, base) + conver_tString[n % base]

print(to_string(2835, 16))


print(sys.getrecursionlimit())



    
#base case = condition that stops the recursion
#recursive case = function calling itself with a modified argument

