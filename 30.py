#   Can you store the same function under multiple names in a dictionary? Test it and
# explain what happens.
def upper (a):
    return a.upper()
def lower (a):
    return a.upper()
def title (a):
    return a.upper()
sm= {
    "upper" : upper,
    "lower" : lower,
    "title" : title
}
stringm="lower"
print(sm[stringm]("animal"))

