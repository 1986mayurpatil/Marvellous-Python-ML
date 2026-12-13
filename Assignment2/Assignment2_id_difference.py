a = 10 # This is variable
b = 10 # This is variable

print(id(a))  # Variable store references not values
print(id(b))  # Same value as variable a because the reference is same for both

a = [10] # This is List
b = [10] # This is List

print(id(a))  # Lists are mutable, Here separate memory is allocated for a = [10]
print(id(b))  # Here separate memory is allocated for b = [10], so both address is different