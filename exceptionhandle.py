'''x=int(input("Enter a number: "))
y=int(input("Enter another number: "))
try:
    print(x/y)
except ZeroDivisionError as e:
    print(e)
except ValueError as e:
    print(e) 
finally:
    print("done")


for i in range(5):
    if i==3:
        break
    print(i)
else:
    print("done")
try:
    a=int(input())
    print(a)
except valueerror as e:
    print(e)
else:
    print("done")
 
 
 #tap to throw an error
a=int(input("Enter a number: "))
if a<0:
    raise ValueError("Negative value is not allowed")
else:
    prit(a) 



#keep asking avalid integer number if not valid integer number,print error
while True:
    try:
        num = int(input("Enter a valid integer: "))
        print("valid integer:", num)
        break
    except ValueError as e:
        print(e)
        '''
#handle index error while accessing list elements if it is out of the range handle list
l=[1,2,3,4,5,6]
try:
    print(l[0])
except IndexError as e:
    print(e)