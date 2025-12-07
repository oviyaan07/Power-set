import math
def printpowerset(set,setsize):
    powersetsize=int(math.pow(2,setsize))
    outer=0
    inner=0
    
    for outer in range(0,powersetsize):
        for inner in range(0,setsize):
            if((outer&(1<<inner))>0):
                print(set[inner],end=" ")
        print()
size=int(input("enter the size of the set"))
set=[]
for i in range(size):
    n=int(input("enter the element"))
    set.append(n)
printpowerset(set,size)