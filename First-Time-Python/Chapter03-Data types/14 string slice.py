#Str[M: N: K] 字符串[起始索引: 结束索引: 步长]
Str = "〇一二三四五六七八九十"

print(Str)       # 〇一二三四五六七八九十
print(Str[::])   # 〇一二三四五六七八九十
print(Str[5::])  # 五六七八九十
print(Str[:5:])  # 〇一二三四
print(Str[::2])  # 〇二四六八十
print(Str[::-1]) # 十九八七六五四三二一〇