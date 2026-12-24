class ChaiOrder:
    def __init__(self, tea_type, sweetness, size):
        self.tea_type = tea_type
        self.sweetness = sweetness
        self.size = size

    @classmethod
    def from_dict(cls, order_data):
        return cls(
            order_data["tea_type"],
            order_data["sweetness"],
            order_data["size"],
        )

    @classmethod
    def fromString(cls, order_string):
        tea_type, sweetness, size = order_string.split("-")
        return cls(tea_type, sweetness, size)


class ChaiUtils:
    @staticmethod
    def is_valid_size(size):
        return size in ["Small", "Medium", "Large"]


print(ChaiUtils.is_valid_size("Small"))

order1 = ChaiOrder.from_dict(
    {"tea_type": "Ginger", "sweetness": "Low", "size": "Medium"}
)
order2 = ChaiOrder.fromString("Cardamom-High-Small")
order3 = ChaiOrder("Masala", "High", "Small")

print(order1.__dict__)
print(order2.__dict__)
print(order3.__dict__)
