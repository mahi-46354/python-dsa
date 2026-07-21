

dict={"name":"sriram","Gender":"female","age":22}
dict["name"]="uma"

dict.update({"age":89})
print(dict)
print(dict.get("age"))
print(dict.keys())
print(dict.values())
print(dict.items())
def count(*args):
    print(type(args))
count(1, 2, 3)  
def dict_count(**kwargs):
    print(type(kwargs))
dict_count(name="sriram", age=22,gender="Male")
s="uma mahewari"
s=s[1:-1]
print(s)
while True:
    print("hello")
    break
n=int(input("Enter the element: "))
sum=0
for i in range(1,n+1):
    sum+=i
print(sum)

    
    
    