import keyword

print(len(keyword.kwlist))
print(keyword.kwlist)
print(keyword.softkwlist)



'''
# Python 3.14 Keywords(Python关键字)

# 1. 条件判断与逻辑运算(Conditional Statements & Logical Operators)
False       # 假，布尔值
None        # 空值，表示没有值
True        # 真，布尔值
and         # 与，逻辑与（两个条件同时成立）
or          # 或，逻辑或（至少一个条件成立）
not         # 非，逻辑取反
if          # 如果，条件判断
elif        # 否则如果，继续判断其他条件
else        # 否则，处理前面条件均不成立的情况
in          # 在……之中，成员关系判断
is          # 是，判断两个对象是否为同一个对象

# 2. 循环控制(Loop Control)
for         # 对于，遍历序列或可迭代对象
while       # 当……时，满足条件时重复执行
break       # 打破，立即终止当前循环
continue    # 继续，跳过本轮循环，进入下一轮
pass        # 占位，不执行任何操作

# 3. 函数与返回(Functions & Return)
def         # define, 定义函数
return      # 返回，结束函数并返回结果
lambda      # 匿名函数，创建简短的函数
yield       # 产生，返回一个生成器值并暂停执行

# 4. 异常处理(Exception Handling)
try         # 尝试，执行可能发生异常的代码
except      # 除……之外，捕获并处理异常
finally     # 最终，无论是否发生异常都会执行
raise       # 引发，主动抛出异常
assert      # 断言，检查条件是否成立

# 5. 模块导入(Module Import)
import      # 导入模块
from        # 从……，指定导入来源
as          # 作为，为导入的对象设置别名

# 6. 类与变量作用域(Classes & Variable Scope)
class       # 类，定义一个类
global      # 全局的，声明使用全局变量
nonlocal    # 非局部的，声明使用外层函数中的变量

# 7. 上下文管理与删除(Context Management & Deletion)
with        # 使用上下文管理器，管理资源
del         # 删除，删除变量引用或容器中的元素

# 8. 异步编程(Asynchronous Programming)
async       # 异步，定义异步函数等
await       # 等待，等待异步操作完成
'''