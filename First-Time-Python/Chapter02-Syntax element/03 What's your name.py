name = input("尊姓大名？")
#My answer
print("原来叫",name,"啊")
print(name[0],"哥好！")

#用f-string
print(f"原来叫{name}啊")
print(f"{name[0]}哥好！")

#用sep=""去掉print()中变量间的空格
print("原来叫", name, "啊", sep="")
print(name[0], "哥好！", sep="")