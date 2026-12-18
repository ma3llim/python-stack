# List
fruits = ["mango", "banana", "pineapple", "papaya"]
fruits.append("strawberry")

# print(f"Fruits: {fruits}")

fruits.remove("mango")
# print(f"Fruits: {fruits}")

special_fruits = ["mango", "pineapple", "papaya"]
optional_fruits = ["banana"]

optional_fruits.extend(special_fruits)
# print(f"Optimal Fruits: {fruits}")


suger_levels = [1, 2, 3, 4, 5]
# print(f"Maximum sugar level: {max(suger_levels)}")
# print(f"Maximum sugar level: {min(suger_levels)}")


base_liquid = ["water", "milk"]
extra_liquid = ["giner"]
full_liquid = base_liquid + extra_liquid

print(f" Full Liquied: {full_liquid}")
print(f" Full Liquied Multiple : {full_liquid * 3}")


# Bytearray
raw_data = bytearray(b"water")
replace_raw_data = raw_data.replace(b"wa", b"t")
print(replace_raw_data)
