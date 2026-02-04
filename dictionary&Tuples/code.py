#Dictionaries
dict={"name":"akhil","age":24,"year":2001}
print(dict["name"])
if "name" in dict:
    print("name of person in dictionary is ",dict["name"])
else:
    print("name doesn't exist")
for key in dict:
    print("key :",key," value:",dict[key])
dict["pinCode"]=500049
for k,v in dict.items():
    print("key: ",k,"value: ",v)


#tuples(contains data of same person and immutable)
tup=(502,"sr sriman residency",500049)
print(tup[0])
for ele in tup:
    print(ele)
