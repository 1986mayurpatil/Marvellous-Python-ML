from functools import reduce

def main():
    LstInput = [10,11,12,13,14,15,16,17,18,19,20]

    FilterStrMax5 = list(filter(lambda num: num % 3 == 0 and num % 5 == 0, LstInput))

    print(FilterStrMax5)

if __name__ == "__main__":
    main()