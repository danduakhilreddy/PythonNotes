<------------>
if __name__=="__main__"
lets learn about this
print(value of __name__) it prints main
it is entry point
note:
    if we are executing in file which has main
    then __name__ is main,
    if we call a fucntion in other module, then __name__ will be the module name, in whcih fucntion defination is present


🔹 Two Possible Values of __name__
Situation	__name__ value
File run directly	"__main__"
File imported	"filename"
if __name__ == "__main__" ensures code runs only when the file is executed directly, not when imported.