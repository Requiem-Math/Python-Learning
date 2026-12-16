Wealth = input("请输入你有多少啥币：")

#用format()
if Wealth[-1] in ['R', 'r']:
    USD = eval(Wealth[0: -1])*7.2
    print("你有{:.2f}美刀".format(USD))

#不用format()直接在{}里冒号前写
elif Wealth[-1] in ['D', 'd']:
    RMB = eval(Wealth[0: -1])/7.2
    print(f"你有{RMB:.2f}中国钱")

else:
    print("请重新输入")