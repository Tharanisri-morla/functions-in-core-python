# Write a function describe_person(name, *hobbies) where name is a regular param and
# hobbies are collected into a tuple.
def describe_person(name, *hobbies):
    print(f"my name is {name} and my hobbies are {hobbies}")
describe_person("Tharani","dancing","reading","singing")