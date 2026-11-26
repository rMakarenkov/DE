import math

class Vector:

    def __init__(self,x, y):
        self.x = x
        self.y = y

    def __repr__(self):
        return f"Vector({self.x},{self.y})"

    def __abs__(self):
        return math.hypot(self.x, self.y)

    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)

    def __bool__(self):
        return bool(abs(self))

    def __mul__(self, other):
        return Vector(self.x * other, self.y * other)

    def __eq__(self, other):
        return self.x == other.x and self.y == other.y

v1 = Vector(2, 4)
v2 = Vector(2, 1)
print(v1 + v2 == Vector(4,5))