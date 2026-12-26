from functools import reduce

def main():
    LstInput = [1, 2, 3, 4, 5, 6]

    FilterEvenCountTotal = len(list(filter(lambda nums: nums % 2 == 0, LstInput)))

    print(FilterEvenCountTotal)

if __name__ == "__main__":
    main()