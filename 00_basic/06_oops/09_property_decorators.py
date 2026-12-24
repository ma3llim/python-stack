class TeaLeaf:
    def __init__(self, age):
        self._age = age

    @property
    def age(self):
        return self._age + 2

    @age.setter
    def age(self, age):
        self._age = age


leaf = TeaLeaf(2)
leaf.age = 8
print(leaf.age)
