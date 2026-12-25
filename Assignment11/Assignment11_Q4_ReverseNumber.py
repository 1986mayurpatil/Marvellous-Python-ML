from Validation import AcceptNumber

def Reverse(no):
    rev = 0
    temp = abs(no)

    while temp > 0:
        rev = rev * 10 + temp % 10
        temp = temp // 10

    if no < 0:
        return -rev

    return rev


no = AcceptNumber()

ret = Reverse(no)

print(ret)