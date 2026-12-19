a = int(input())
b = int(input())
x = int(input())
y = int(input())
z = a + b * 1j

#绝对值函数abs()
print(abs(a))
print(abs(z))

#商余函数divmod()  divmod()返回的是一个元组(tuple),而不是单独的整数.
x1, y1 = divmod(x, y)
print(x1)
print(y1)

#幂运算函数pow()

#舍入函数round()
print(round(3.14159))       # 3
print(round(3.14159, 2))    # 3.14
print(round(3.14159, 3))    # 3.142
print(round(1234, -2))      # 1200

#最大值函数max()
print(max(1, 5, 3, 9, 2)) #9
print(max(1.5, 9, 5.6, 4, 3)) #9

a = [12, 5, 38, 21, 7]
print(max(a)) #38

#最小值函数min()
print(min(1, 5, 3, 9, 2)) #1

print(min(1.5, 9, 5.6, 4, 3)) #1.5
a = [12, 5, 38, 21, 7]

print(min(a)) #5