print("---- False Bool DataType values ----")

print(bool(False))         # False -> Boolean False
print(bool(None))          # False -> Absence of a value
print(bool(0))             # False -> Integer zero
print(bool(0.0))           # False -> Floating-point zero
print(bool(0j))            # False -> Complex zero
print(bool(""))            # False -> Empty string
print(bool([]))            # False -> Empty list
print(bool(()))            # False -> Empty tuple
print(bool({}))            # False -> Empty dictionary
print(bool(set()))         # False -> Empty set
print(bool(frozenset()))   # False -> Empty frozen set
print(bool(range(0)))      # False -> Empty range
print(bool(b''))           # False -> Empty bytes
print(bool(bytearray()))   # False -> Empty bytearray