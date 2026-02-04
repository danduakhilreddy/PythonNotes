<---------------->
->reuse code written by someone else
->eg:squareroot, power etc
->lets use math module
    import math
    now we can use 
    math.sqrt(16)
    math.pow(2,5) etc
->to get all fucntions of math module
    dir(math)
    or
    google it
->math.pi
->math.log10(100)
->math.floor(2.3)//2
->math.ciel(2.3)//3
 

lets use calender similarly
import calender
cal =calender.month(2016,1)
//prints jan 2016 calender
calender.isleap(2016)
dir(calender)//to get all fucntions


**google for using modules

writing own module
to import fucntions from other file
    import fucntions//functions is file in same level
to use them fucntions.func_name()
we can also import as 
    import fucntions as f
    now use f.func_name()
what if it is not same directory
import dire.subdire.functions as f

*** so we can use anywhere
use system path
import sys
sys.path.append("C:\Code")
import functions as f