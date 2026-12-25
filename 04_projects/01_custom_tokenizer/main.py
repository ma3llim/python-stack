import tiktoken

enc = tiktoken.encoding_for_model("gpt-4o")

text = "Hey There! My name is Mohd Sameer"

tokens = enc.encode(text)

print(f"Tokens: {tokens}")
print("="*50)

decoded = enc.decode([25216, 3274, 0, 3673, 1308, 382, 31564, 67, 38569, 259])
print(f"Decoded: {decoded}")