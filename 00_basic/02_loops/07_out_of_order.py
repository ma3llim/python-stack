flavours = ["Ginger", "out of stock", "lemon", "Discontined", "Tulsi"]

for flavour in flavours:
    if flavour == "out of stock":
        continue
    elif flavour == "Discontined":
        print(f"Discounntined item found: {flavour}")
        break

print("Out side of loop")
