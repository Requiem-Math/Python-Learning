#长度函数len()
a = "Python"
print(len(a))
print(len(a[0:3]))

#字符转换函数str()
a = 123

print(str(a))
print(type(str(a)))

b = 1.23

print(str(b))
print(type(str(b)))

c = [1, 2, 3]
print(str(c))
print(type(str(c)))

#进制转换函数
print(bin(a))
print(oct(a))
print(hex(a))

#Unicode编码转换 0-114111
#知道字符找Unicode码 ord()
#知道Unicode码找字符 chr()
print(ord("武"))
print(chr(1031))
#ord和chr互为反函数
#ord(chr(u)) = u
#chr(ord(x)) = x

#♈♉♊♋♌♍♎♏♐♑♒♓
for i in range(12):
    print(chr(9800 + i), end="")