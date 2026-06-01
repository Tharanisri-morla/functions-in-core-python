# Write
# a
# function
# multiply_all(*args)
# that
# returns
# the
# product
# of
# all
# numbers
# passed.
def multiply_all(*args):
    mul=1
    for n in args:
        mul=mul*n
    print(mul)
multiply_all(3,2,4,44,5,6,78,6)