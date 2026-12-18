names = ["Hitesh", "Meera", "Sam", "Ali"]
bills = [50, 60, 70, 80]

for name, amount in zip(names, bills):
    print(f"{name} Paid: {amount} Rupee")
