from Validation import AcceptNumber

def DisplayReverse(no):
    for i in range(no, 0, -1):
        print(i, end=" ")

no = AcceptNumber(positive=True)

DisplayReverse(no)