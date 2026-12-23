def MultiplicationTable(number):
    for index in range(1, 11):
        print(number * index, end=" ")

while True:
    try:
        arg = int(input("Please enter number : "))
        table = MultiplicationTable(arg)
        break
    except ValueError:
        print("Insert integer")