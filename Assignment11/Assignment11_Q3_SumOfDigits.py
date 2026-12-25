from Validation import AcceptNumber

def SumDigits(no):
    total = 0

    for digit in str(abs(no)):
        total = total + int(digit)

    return total


no = AcceptNumber()

ret = SumDigits(no)

print(ret)