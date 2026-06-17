n=int(input("enter the largest number->"))
m=int(input("enter the second largest number->"))
o=int(input("enter the third or the lowest number if not press 0->"))
operation=input("enter a operation(+,-,*,/):")
if operation=="+" :
    print(n+m+o)
elif operation=="-" :
    print(n-m-o)
elif operation=="*" :
    print(n*m*o)
elif operation=="/" :
    print(n/m or n/o or m/o)
else:
    print('invalid operation')
print("calculator finished")
input("press enter to exit....")

