def addAll(arr):
    total=0
    for ele in arr:
        total=total+ele
    return total


list1=[3,5,5,34]
list2=[34,54,3,2]
lis1Tot=addAll(list1)
print(lis1Tot)
list2Tot=addAll(list2)
print(list2Tot)

def add(a=0,b=0):#default argumnents
    """
    this fucntion taking two inputs 
    and returns sum    
    """
    total=a+b
    return total
tot=add(b=10,a=6)
print(tot)
