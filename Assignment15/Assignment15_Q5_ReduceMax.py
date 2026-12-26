from functools import reduce

def main():
    LstInput = [5,6,7,8,9,10]

    Max = reduce(lambda a,b: a if a > b else b , LstInput)

    print(Max)

if __name__ == "__main__":
    main()