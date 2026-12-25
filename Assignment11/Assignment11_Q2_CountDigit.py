from Validation import AcceptNumber

def CountDigits(no):
    return len(str(abs(no)))


no = AcceptNumber()

ret = CountDigits(no)

print(ret)