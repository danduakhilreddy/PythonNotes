import json as j
with open("data.txt", "r") as file:
    content = file.read()

print(content)
d=j.loads(content)
print(d)
print(d["akhil"])
print(d["akhil"]["pincode"])
