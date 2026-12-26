def main():
    LstInput = [5,6,7,8,9,10]

    OddList = list(filter(lambda nums: nums % 2 != 0, LstInput))

    print(OddList)

if __name__ == "__main__":
    main()