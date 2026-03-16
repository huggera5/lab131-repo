# Скоріше за все через якісь нюанси працювати правильно не буде

from shapes import *
from sys import argv

with open(argv[1]) as f:
    lines = f.readlines()

top_perim = ["", 0]
top_area = ["", 0]
for line in lines:
    parts = line.split()
    args = [float(n) for n in parts[1:]]
    shape = shapes_dict[parts[0]](*args)

    perim: float = shape.perimeter()
    area: float = shape.area()
    if perim > top_perim[1]:
        top_perim[0] = f"{parts[0]} {perim}"

        top_perim[1] = perim

    if area > top_area[1]:
        top_area[0] = f"{parts[0]} {area}"

        top_area[1] = area

print("Top perim:", top_perim[0])
print("Top area:", top_area[0])
