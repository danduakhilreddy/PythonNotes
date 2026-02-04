<----------->
1.[] used for creating list
2.items=["kald","kdsl","dkf"]
3.sequence of memeory locations, so can be accessed by index
items[0]
4.can modify
    items[0]='chips'
5.lists are mutable
6.to access range of elements same as string
    itmes[0:2]//get index 0 and 1
7.negative indexing
    items[-1] last element
8.//apending new element
    items.append("butter")
9.inserting element at specific position
    items.insert(1,"butter")//inserts at index 1, moves all elements right by 1,from index 1
10.adding lists(combining) by +
    var1=["kdl","kld"]
    var2=["akhil","reddu"]
    var3=var1+var2//list of all elements combined
11.var3+"soda"//throws error
+=>same elements on left and right
12.len(items)//to get length of list
13.to read any elements exists in list
    "bread" in items //returns bool value
14.can store heterogenous data and allows duplicates
15.support nested lists
methods
->append()
->insert()
->pop()by index, default is last
->extend() to add multiple ele's, lst.extend([3,4,5])
->remove()//by value
->sort()
->sort(reverse=True) //to reverse sort
->var temp=sorted(var1) //returns new list
->reverse()
->clear()
->.count(ele) to count ele
to create empty list
lst=[] or lst=list()
->var =temp//refernce copy be carefull
-> var=temp.copy()//shallow copy