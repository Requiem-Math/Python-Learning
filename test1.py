import numpy as np
import matplotlib.pyplot as plt
import scipy
import sympy as sp

# 求矩阵的特征值
A = np.array([[1, 2], [3, 4]])
print("特征值：", np.linalg.eigvals(A))

# 符号求导
x = sp.symbols('x')
f = x**3 + 2*x**2 + 3*x
print("导数：", sp.diff(f, x))

# 绘制函数图像
x = np.linspace(-5, 5, 100)
y = x**2

plt.plot(x, y)
plt.grid()
plt.show()