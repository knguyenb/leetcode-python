my_dict = dict(name = "John", age = 36, country = "Norway")

another_dict = {
    "brand" : "Ford",
    "model" : "Mustang",
    "year" : 2029
}
print(my_dict)

x = another_dict.get("model")
y = another_dict.get("price", 1500000)
print(x)
print(y)