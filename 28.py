#  Store the functions upper, lower, and title (string methods) in a dictionary. Let the user
# choose which one to apply.
def upper (a):
    return a.upper()
def lower (a):
    return a.lower()
def title (a):
    return a.title()
sm= {
    "upper" : upper,
    "lower" : lower,
    "title" : title
}
stringm="upper"
print(sm[stringm]("animal"))







































