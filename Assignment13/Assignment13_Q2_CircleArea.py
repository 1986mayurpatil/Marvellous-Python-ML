import math
from Validation import AcceptNumber

def CircleArea(radius):
    return math.pi * radius * radius

radius = AcceptNumber("Enter radius: ", positive=True, decimal=True)

ret = CircleArea(radius)

print("Area of circle:", round(ret, 2))