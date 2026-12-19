a = float(input())
b = float(input())

z = complex(a, b) #或者用 z = a + b * 1j

#实部z.real 虚部z.imag
print(z.real)
print(z.imag)

#共轭复数z.conjugate()
print(z.conjugate())

#模长abs(z)
print(abs(z))