from Validation import AcceptNumber

def ChkPrime(no):
    if no < 2:
        return False

    for i in range(2, no):
        if no % i == 0:
            return False

    return True


no = AcceptNumber()

if ChkPrime(no):
    print("Prime Number")
else:
    print("Not Prime Number")