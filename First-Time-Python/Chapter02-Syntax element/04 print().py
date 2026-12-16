import sys
value1 = input()
value2 = input()
value3 = input()
print(value1, value2, value3, sep=' ', end='\n', file=sys.stdout, flush=False)
#sep 是 separator（分隔符）
#\n 是换行符（Newline）
#sys.stdout：标准输出，通常就是终端或控制台
#flush 控制是否立即刷新输出缓冲区。