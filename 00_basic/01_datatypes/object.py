# Mutable
sugar_amount = 2
print(f"Initial Sugar: {sugar_amount}")

sugar_amount = 12
print(f"Initial Sugar: {sugar_amount}")

print(f"ID of 2: {id(2)}")
print(f"ID of 12: {id(12)}")

# Immutable
spice_mix = set()
print(f"Initial Spice Mix: {id(spice_mix)}")
print(f"Initial Spice Mix Set : {spice_mix}")

spice_mix.add("Ginger")
spice_mix.add("Cardamon")

print(f"After Spice Mix id: {id(spice_mix)}")
print(f"After Spice Mix: {spice_mix}")