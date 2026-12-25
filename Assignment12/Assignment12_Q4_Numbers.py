from Validation import AcceptNumber

def Display(no):
    for i in range(1, no + 1):
        print(i, end=" ")

no = AcceptNumber(positive=True)

Display(no)