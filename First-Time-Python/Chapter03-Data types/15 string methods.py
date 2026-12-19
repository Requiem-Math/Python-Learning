#转换为小写 Str.lower()
print("THANKS".upper())

#转换为大写 Str.upper()
print("Python".lower())

#首字母大写其余小写 Str.capitalize()
print("hello world".capitalize())

#每个单词首字母大写 Str.title()
print("hello world".title())

#删除两端空白字符 Str.strip()
print(" hi ".strip())
#删除str中左侧右侧chars中列出的字符 Str.strip(chars)
print("Python".strip("Pn"))

#在iter变量除最后元素外每个元素后增加一个str str.join(iter)
print(",".join("12345"))
#join()可以连接字符串列表
print(",".join(["Python", "C", "C++"]))

#替换指定内容 str.replace(old,new)
print("hello".replace("l", "x"))

#分割字符串 str.split()
print("a b c".split())

#统计子串出现次数 str.count(x)
print("banana".count("a"))

#查找子串位置 str.find(x)
print("banana".find("n"))

#判断是否以指定内容开头 str.startswith(x)
print("Python".startswith("Py"))

#判断是否以指定内容结尾 str.endswith(x)
print("Python".endswith("on"))

#字符串str根据宽度width居中，用fillchar填充 str.center(width, fillchar)
print("python".center(20, "="))