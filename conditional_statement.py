'''

        x=1    *****
        x=2    *****
        x=3    *****
        x=4    *****
        x=5    *****  


for x in range(1,6):
    for y in range(1,6):
        print(y,end="")
    print()
===========================>>

    *
    **
    ***
    ****
    ***** 
for x in range(1,6):# x=1,x=2 ,x=3
   for y in range(1,x+2):# x=1+1.x=2+1 x=3+1
       print(x*x,end="")
   print() 


    ===========================>>

A
BB
CCC
DDDD
EEEEE '''

for x in range (65,70):
    for y in range(65,x+1):
        print(chr(y),end="")
    print()



#print(chr(83))





  


