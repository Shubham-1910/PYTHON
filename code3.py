# f = open("file.txt", "r")
# data = f.read()
# print(type(data))


f = open("file.txt", "r")
data = f.readlines()
print(data)
f.close()