from Validation import AcceptNumber

def ChkPerfect(no):
    if no <= 1:
        return False
    total = 0
    for i in range(1, no // 2 + 1):
        if no % i == 0:
            total = total + i
    return total == no

no = AcceptNumber()

if ChkPerfect(no):
    print("Perfect Number")
else:
    print("Not Perfect Number")