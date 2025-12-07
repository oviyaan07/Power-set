def totalflips(num1,num2):
    flip=0
    while(num1>0 or num2>0):
        t1=num1&1
        t2=num2&2
        if t1!=t2:
            flip=flip+1
        num1=num1>>1
        num2=num2>>1
    return flip
num1=int(input("enter a number"))
num2=int(input("enter a number"))
f=totalflips(num1,num2)
print(f"the total number of flips required is {f}")