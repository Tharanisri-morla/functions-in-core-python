# Write a function area_of_rectangle(length, width) that returns length * width. Call it with
# values 6 and 4.
def  area_of_rectangle():
    length=int(input("Enter length of rectangle in cm  : "))
    width=int(input("Enter width of rectangle in cm  :  "))
    return length, width,length*width
length, width,result= area_of_rectangle()

print(f"The area of rectangle for given {length} and {width} is {result} cm^2")
# Explain in your own  words: why do we use functions instead of writing code
# directly?
# to make easier for understanding and using it manytimes