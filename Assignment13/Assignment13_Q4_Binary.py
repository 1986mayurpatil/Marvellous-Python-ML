from Validation import AcceptNumber

def Binary(no):
    return format(no, "b")


no = AcceptNumber()

ret = Binary(no)

print("Binary equivalent:", ret)