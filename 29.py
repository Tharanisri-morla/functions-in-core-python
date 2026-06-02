# Write a function that returns another function. Example: make_multiplier(3) should
# return a function that multiplies any number by 3.
def mul(func,value):
    return func(value)
def make_multiplier(x):
    return 3*x
print(mul(make_multiplier,6))
    