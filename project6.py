import math
def find_circumference(radius):
    circumference=2*math.pi*radius
    return circumference
r=float(input("enter the radius of the circle"))
result=find_circumference(r)
print("the circumference of the circle is:", result)
