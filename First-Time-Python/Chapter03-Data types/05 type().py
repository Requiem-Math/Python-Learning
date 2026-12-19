print(type(1))       # <class 'int'>
print(type(1.0))     # <class 'float'>
print(type(1 + 2j))  # <class 'complex'>
print(type("123"))   # <class 'str'>
print(type(True))    # <class 'bool'>

print(int(1.0))      # 1
print(int(3.9))      # 3
print(int(-3.9))     # -3 int() 对浮点数转换时，直接截去小数部分，而不是四舍五入。
print(int("123"))    # 123

print(float(1))       # 1.0
print(float(123))     # 123.0
print(float("3.14"))  # 3.14
print(float("1e3"))   # 1000.0


print(f"{float(1):.3f}")