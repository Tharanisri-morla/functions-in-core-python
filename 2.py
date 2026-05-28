# Write a function called add(a, b) that returns the sum of two numbers.
def add():
    a=int(input("Enter 1st number to add : "))
    b=int(input("Enter 2nd number to add : "))
    return a,b, a+b
a,b,result=add()
print(f"The addition of {a} and {b} is {result}")