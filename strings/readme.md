<-------->
1. used to store text data
2. its sequnce of characters, we can access using index var[ind]
3.strings are immutale in python
    var[ind]='a' throws error
    var="akhil" //change the string but, can't edit the string
3.//to get substring
    str[start:end]//start index to end-1 index
4.str[start:]//starts from start till end
5.str[:end]//from 0 index to end-1
6.var="akhil" or var='akhil' both are same, use "" when string has ', eg: "let's code python"
7.to take multi line input use '''
eg: var='''akhil jlkd flkjf j
jfdlkj 
dljfd'''
then it consider as single string
internally its stores using new line character
  eg: akhil dkfj dkds \n jkdfj  \njdskj 
8.use + to concatate
    eg:str1="kdjfls "
        num=5
        print(str1+num)//throws error
        to do this
****convert number to string
        str1+str(num)//converst to string