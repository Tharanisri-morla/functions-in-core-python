#   What happens if you call a function with fewer arguments than parameters? Try it and
# note the error.
def multiply(a, b, c):
    return a*b*c
print(multiply(10,2))
# output  Traceback (most recent call last):
#   File "C:\Users\thara\PycharmProjects\functions core python\7.py", line 5, in <module>
#     print(multiply(10,2))
#           ~~~~~~~~^^^^^^
# TypeError: multiply() missing 1 required positional argument: 'c'
#
# Process finished with exit code 1
