# String
name = "John"
print(f"Name: {name}")


print(f"Name 1 Character: {name[0]}")
print(f"Name 2 Character: {name[1]}")
print(f"Name 3 Character: {name[2]}")
print(f"Name 4 Character: {name[3]}")


desc = "Aromatic and Bold"
print(f"First Word: {desc[:8]}")
print(f"Last Word: {desc[12:]}")
print(f"Reversed String: {desc[::-1]}")

label_text = "Samêêr"
encoded_label = label_text.encode("utf-8")
decoded_label = encoded_label.decode("utf-8")

print(f"Non Encode Label: {label_text}")
print(f"Encode Label: {encoded_label}")
print(f"Decode Label: {decoded_label}")
