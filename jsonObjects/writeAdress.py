import json as j
address={}
address["akhil"]={
    "Hno":502,
    "BuildName":"sr sriman residency",
    "pincode":500049
}
address["chotu"]={
    "Hno":100,
    "BuildName":"jp city",
    "pincode":500049
}
print(address)
s=j.dumps(address)
print(s)
with open("data.txt", "w") as file:
    file.write(s)
