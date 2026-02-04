learnings from this module
1->creating new file and write to it
2->reading file line by line
3->file open modes
4->with statement

notes:
    f=open("complete path(use // for paths)","w"or"r"or"a")//for write or read or append
    eg:open("C:\\data\\funny.txt","w")
   # to write
    f.write("kldjfk kdjflj")
    f.close()//close file, will close all resources os used for creating and opeations on file
    ->if write on same file, it overrites it
    ->to append , to avoid over write use "a" mode
   # to read line by line
   f=open("C:\\data\\funny.txt","r")
   
   print(f.read())//to print entire data and prints
    //use for loop to read line by line
f    for line in f:
        tokens=line.split(' ')//to splits to tokens with spaces(words) list of words
        print(str(tokens))//to show nicely as a string
        print(len(tokens))//number of words in each line
        print(l)
   f.close()

\\\\
r->opens file and reading only, throws error if file don't exits
w->opens file for writing only, if file doesn't exists then it will create new one,if exists overwrites it
r+->opens file for both reading and writing , dont create file if not exists
w+->opens file for reading and writing,if file doesn't exists then it will create new file . if exists overwrites it
a->open files is append mode, appends to existing content

//with statement(to avoid explicitly closing file)
with open("path","r") as f:
    print(f.read())
no need to close explicitly
to check
print(f.closed) flag says file open or close
why we are using \\?
because \ is escape character in python
if file name is newone
then \newone , python thinks as \n as new line character, so we use \\
