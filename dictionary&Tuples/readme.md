*Dictionary
->used to store key value pairs(maps)
->syntax:dic={key:value,}
->to acess dic[key]
->keys are unique
->to add new element dic[key]=value
->order has no importance(not followed here)
->to delete element -> del dict[key]
->to print all elements
    use loop as
    for key in d:
        key,dict[key]
    another ways is
        for k,v in dict.items():
            print(k,v)
->element exists or not
    key in dict(return bool value)
->dict.clear() to clear whole dictionary

*Tuples
->tuples are list of values grouped together
->syntax var=(3,4,5)
->similar to list,can access through syntax
->note:
    list are used to stores all similar meaining values(homogenous)
        eg:list of all expenses,list of names etc
    tuples are one purpose(of same person)
        eg:(502,"sr sriman residency",500049)//same person
->tuples are immutable