x1, y1 = map(float, input().split())
x2, y2 = map(float, input().split())
distance = complex(x1 - x2, y1 - y2)
print(f"距离是{abs(distance):.2f}")

#str.split(sep=None, maxsplit=-1)