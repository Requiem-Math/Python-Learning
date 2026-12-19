import time
#当前时间戳time.time() 从Unix纪元开始经过的秒数，是浮点数
print(time.time())
#以易读的字符串形式表示时间戳time.ctime()，是字符串
print(time.ctime())
#将当前时间转换为计算机可处理的时间结构time.gtime()
print(time.gmtime())