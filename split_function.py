f = open("random_text.txt", "r")

print(f.read().split())

for x in f.read().split(" "):
    print(x)