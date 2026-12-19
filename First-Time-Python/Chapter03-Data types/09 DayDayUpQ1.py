a = float(input("每天进步："))
b = int(input("坚持天数："))
dayup = pow(1.0 + a, b)
daydown = pow(1.0 - a, b)

print("向上：{:.2f}，悠闲：{:.2f}".format(dayup, daydown))