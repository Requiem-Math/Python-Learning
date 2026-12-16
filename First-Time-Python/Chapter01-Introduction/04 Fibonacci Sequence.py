#直接生成数和逗号
a, b = 1, 1
while a <1000:
    print(a, end=", ") #print(a)相当于print(a, end='\n') 其中\n是换行
    a, b = b, a+b


#生成逗号前先判断
while a < 1000:
    print(a, end="")
    a, b = b, a + b
    if a < 1000:
        print(", ", end="")


#用list
a, b = 1, 1
numbers = []

while a < 1000:
    numbers.append(str(a))
    a, b = b, a + b

print(", ".join(numbers))