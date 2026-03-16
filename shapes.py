import math


class Triangle:
    def __init__(self, a, b, c):
        self.a = a
        self.b = b
        self.c = c

    def perimeter(self):
        return self.a + self.b + self.c

    def area(self):
        try:
            s = self.perimeter() / 2
            return math.sqrt(s * (s - self.a) * (s - self.b) * (s - self.c))
        except ValueError:
            return 0


class Rect:
    def __init__(self, a, b):
        self.a = a
        self.b = b

    def perimeter(self):
        return 2 * (self.a + self.b)

    def area(self):
        return self.a * self.b


class Trapeze:
    def __init__(self, a, b, c, d):
        self.a = a
        self.b = b
        self.c = c
        self.d = d

    def perimeter(self):
        return self.a + self.b + self.c + self.d

    def area(self):
        # Тести рандомні тому тільки для правильного не вийде
        # side_right_triag_base = abs(self.a - self.b) / 2
        #
        # h = math.sqrt(self.c**2 - side_right_triag_base**2)
        #
        # return ((self.a + self.b) / 2) * h

        if self.a == self.b:
            if self.c != self.d:
                return 0

            return self.a * self.c

        numerator = (
            (-self.a + self.b + self.c + self.d)
            * (self.a - self.b + self.c + self.d)
            * (self.a - self.b + self.c - self.d)
            * (self.a - self.b - self.c + self.d)
        )

        diff = abs(self.a - self.b)

        try:
            return ((self.a + self.b) / (2 * diff)) * math.sqrt(numerator)
        except ValueError:
            return 0


class Parallelogram:
    def __init__(self, a, b, h):
        self.a = a
        self.b = b
        self.h = h

    def perimeter(self):
        return 2 * (self.a + self.b)

    def area(self):
        return self.a * self.h


class Circle:
    def __init__(self, r):
        self.r = r

    def perimeter(self):
        return 2 * math.pi * self.r

    def area(self):
        return math.pi * self.r**2


shapes_dict = {
    "Triangle": Triangle,
    "Rectangle": Rect,
    "Trapeze": Trapeze,
    "Parallelogram": Parallelogram,
    "Circle": Circle,
}
