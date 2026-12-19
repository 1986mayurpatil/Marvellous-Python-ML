import sys

Value = input("Enter a value: ")

print("Data type:", type(Value))
print("Memory address:", id(Value))
print("Size in bytes:", sys.getsizeof(Value))