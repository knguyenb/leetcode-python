nums = [1,2,3,4,5]
doubled = list(map(lambda x : x * 2, nums))
print(doubled)

odd_numbers = list(filter(lambda x : x % 2 != 0, nums))
print(odd_numbers)

even_numbers = list(filter(lambda x : x % 2 == 0, nums))
print(even_numbers)

students = [("Emily", 22), ("Tobias", 20), ("Linus", 20)]
sorted_students = sorted(students, key = lambda x: x[1])
print(sorted_students)

words = ["apple", "pie", "banana", "cherry"]
sorted_words = sorted(words, key = lambda x:len(x))
print(sorted_words)