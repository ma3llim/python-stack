class Chai:
    def __init__(self, title, amount):
        self.title = title
        self.amount = amount

    def sumary(self):
        return f"{self.title} Chai is price of {self.amount}"


order = Chai("Masala", 45)

print(order.sumary())
