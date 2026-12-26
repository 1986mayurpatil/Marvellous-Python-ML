from functools import reduce

def main():
    LstInput = ["Java","Python","JS","ABC","Marvellous","New","Program"]

    FilterStrMax5 = list(filter(lambda str: str if len(str) > 5 else None, LstInput))

    print(FilterStrMax5)

if __name__ == "__main__":
    main()