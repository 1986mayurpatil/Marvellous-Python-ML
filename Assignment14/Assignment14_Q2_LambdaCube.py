def main():
    while True:
        try:
            No = int(input("Please enter number : "))
            break
        except ValueError:
            print("Invalid input. Please enter an integer.")
    
    LambdaCube = lambda No: No * No * No
    Cube = LambdaCube(No)

    print(f"Cube of number is {No} : ", Cube)

if __name__ == "__main__":
    main()