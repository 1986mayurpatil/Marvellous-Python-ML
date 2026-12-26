from functools import reduce

def main():
    LstInput = [4,5,6,7]

    RecuceMultiAll = reduce(lambda x,y: x * y, LstInput)

    print(RecuceMultiAll)

if __name__ == "__main__":
    main()