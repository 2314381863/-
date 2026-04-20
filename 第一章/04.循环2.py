'''# 猜数小游戏
import random
random_num = random.randint(1,100)  #随机生成数
while True:
   num = int(input("请输入你猜测的数字:"))

   if num < random_num:
       print("你输入的数字小了")
   elif num > random_num:
       print("你输入的数字大了")
   else:
       print("恭喜你猜中了")
       break

print("游戏结束!")'''
# 需求1：将1-1000之间（含1000）所有的5的倍数的数字累加起来。

'''num = 0
for i in range(1,1001):
    if i % 5 == 0:
        num += i
print(num)'''

# 需求2：统计字符串"akiwksjakdiklowiqaamnvbamvaxnsjdsjkaaxkjd"字符串中有多少个a和k。

'''n = "akiwksjakdiklowiqaamnvbamvaxnsjdsjkaaxkjd"  #定义字符串
m = 0   #定义m为a和k的个数
for i in n:
    if i =="a" or i =="k":    #判断是否有a或k
        m += 1
print(m)'''






