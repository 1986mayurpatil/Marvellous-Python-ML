a = 10 # This is variable
b = 10 # This is variable

print(id(a))  # Variable store references not values
print(id(b))  # Same value as variable a because the reference is same for both

print(id(a) == id(b))  # Comparison is true because both reference is same