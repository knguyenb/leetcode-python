#given a string, count how many times each char appears using defaultdict
from collections import defaultdict

string: str = 'banana'

d: defaultdict[str, int] = defaultdict(int)

for char in string:
    d[char] += 1

print(sorted(d.items()))

#given a list, create a defaultdict of the item names with their upper() ones
my_d: defaultdict[str, str] = defaultdict(str)

list_of_strings: list[str] = ["Apple", "Banana", "Mangosteen"]

for string in list_of_strings:
    d[string] = f'{string.upper()}'

print(d)