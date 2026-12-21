from collections import defaultdict

d = defaultdict(int)

numbers = [1, 2, 1, 3, 2, 1]

d = defaultdict(int)

for num in numbers:
    d[num] += 1
print(dict(d))

students = [
    ("Alice", 90),
    ("Bob", 75),
    ("Alice", 85),
    ("Bob", 80)
]

d = defaultdict(list)

for name, grade in students:
    d[name].append(grade)
print(dict(d))

items = [
    ("Alice", "Maths"),
    ("Bob", "Science"),
    ("Alice", "Maths"),
    ("Alice", "Biology")
]

d = defaultdict(set)

for name, subject in items:
    d[name].add(subject)

print(dict(d))

"""
Count the frequency of numbers

Given a list of integers, count how many times each number appears.

Input:
nums = [1, 2, 2, 3, 3, 3, 4]


Expected output:
{1: 1, 2: 2, 3: 3, 4: 1}


Hint: Use defaultdict(int).

Question 2 — Easy
Beginner

Find the first repeated character

Given a string, find the first character that appears more than once.

Input:
string = "programming"


Expected output:
'r'


Hint: Use defaultdict(int) and check whether a character has already appeared.

Question 3 — Easy
Beginner

Group words by their first letter

Given a list of words, group them according to their first character.

Input:
words = ["apple", "ant", "banana", "ball", "cat"]


Expected output:
{    'a': ['apple', 'ant'],    'b': ['banana', 'ball'],    'c': ['cat']}


Hint: Use defaultdict(list) and .append().

Question 4 — Easy
Beginner

Find the most frequent character

Given a string, return the character that appears most frequently.

Input:
string = "mississippi"


Expected output:
'i'


Hint: Count using defaultdict(int), then find the largest value.


Question 5 — Medium
Intermediate

Group Anagrams

This is a classic LeetCode problem: LeetCode 49 — Group Anagrams.

Given a list of strings, group words that contain exactly the same letters.

Input:
strs = ["eat", "tea", "tan", "ate", "nat", "bat"]


Expected output (group order doesn't matter):
[    ["eat", "tea", "ate"],    ["tan", "nat"],    ["bat"]]


Hint:
- Use defaultdict(list).
- Sort each word using sorted().
- Use the sorted letters as your dictionary key.
- Append the original word to the corresponding list.
"""