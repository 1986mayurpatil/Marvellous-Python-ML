def main():
    LstInput = [5,6,7,8,9,10]

    SquareList = list(map(lambda nums: nums * nums, LstInput))

    print(SquareList)

if __name__ == "__main__":
    main()