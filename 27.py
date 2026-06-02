#  Write a function run_twice(func, value) that calls func on value twice and returns the
# final result.
def run_twice(func, value):
    r=func(value)
    r=func(r)
    return r
def dobule(x):
    return x*2
print(run_twice(dobule,5))
