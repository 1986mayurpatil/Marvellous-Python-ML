from functools import reduce

def main():
    LstInput = [5,6,7,8,9,10]

    Sum = reduce(lambda a,b: a + b, LstInput)

    print(Sum)

if __name__ == "__main__":
    main()