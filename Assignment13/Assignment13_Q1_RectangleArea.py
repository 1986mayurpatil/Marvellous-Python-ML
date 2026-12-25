from Validation import AcceptNumber

def RectangleArea(length, width):
    return length * width

length = AcceptNumber("Enter length: ", positive=True, decimal=True)

width = AcceptNumber("Enter width: ", positive=True, decimal=True)

ret = RectangleArea(length, width)

print("Area of rectangle:", ret)